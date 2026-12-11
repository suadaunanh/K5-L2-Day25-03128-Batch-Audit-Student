"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
The report keeps measurements for every lot, including those without alerts.
A lot alert is evidence for targeted review in CVAT.
"""

import argparse
from collections import Counter
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0
MIN_CLASS_BOXES = 5
# A class needs this many boxes before it may raise a lot alert on its own. On the six lots,
# Pedestrian has 5-13 boxes, Truck 8, Bus 2 within 50 m: measured and reported, never alerting alone.
MIN_FLAG_BOXES = 12
GROUND_GAP_M = 0.25          # median (box base - local ground) beyond this is an L-Z alert
XY_SMALL_M = 0.20            # median box-centre-to-points offset of Cyclist + Pedestrian
XY_SMALL_CLASSES = ("Cyclist", "Pedestrian")
YAW_REVERSED_RATE = 0.30     # share of Cyclists reversed (> 135 deg) against the nearest Car
YAW_FLIP_SHARE = 0.60        # reversed / (reversed + aligned < 45 deg): a flipped class turns the usual pattern over
BOX_CODES = ("E2", "E3", "E6")
PEER_METRICS = ("median_base_", "median_ground_gap_", "median_size_", "in_table_4_3_",
                "median_points_center_offset_", "median_points_dx_", "median_points_dy_",
                "median_points_shift_small", "cyclist_reversed_vs_nearest_car",
                "reversed_share_of_reversed_or_aligned")
# Peer comparison (audit_plan.md, section 2): a lot against the median of the other lots,
# per class, only where this lot and at least PEER_MIN_LOTS other lots have >= MIN_CLASS_BOXES boxes.
PEER_MIN_LOTS = 3
PEER_SIZE_RATIO = 0.08       # median length/width/height off the peer median by more than 8 %
PEER_BASE_M = 0.20           # median (base - local ground) off the peer median by more than 0.20 m
PEER_IN_TABLE_DROP = 0.20    # share inside Table 4.3 lower than the peers by more than 0.20
MODEL_WIDE_LOTS = 4          # same alert in >= 4 lots looks like a model weakness, not one lot


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def column_floor(self, box):
        """2nd percentile z of the points under the footprint, from 1 m below the base to the top.
        For a box on a kerb this is the kerb or the wheels, where the ring ground_z sees the road."""
        pts, u, v = self.footprint(box)
        z = pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (pts[:, 2] > base(box) - 1.0)
                & (pts[:, 2] < box["z"] + box["h"] / 2), 2]
        return float(np.percentile(z, 2)) if len(z) >= 5 else None

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

def batch_rule_base(lot, ctx):
    """Median (box base - local LiDAR ground) per class. The VF reference base is evidence only:
    on these lots Cyclist bases move 0.4 m with the terrain (kerbs, slopes), the local ground does not."""
    evidence, flag = {}, False
    for cls, ref in REF_BASE.items():
        boxes = [box for box in lot if box["label"] == cls]
        if not boxes:
            continue
        key = cls.lower()
        median = statistics.median(base(box) for box in boxes)
        evidence[f"median_base_{key}"] = round(median, 3)
        evidence[f"n_{key}"] = len(boxes)
        evidence[f"ref_{key}"] = ref
        ground_gaps = []
        for box in boxes:
            ground = ctx.ground_z(box)
            if ground is not None:
                ground_gaps.append(base(box) - ground)
        evidence[f"n_ground_{key}"] = len(ground_gaps)
        floors = [base(box) - f for box in boxes if (f := ctx.column_floor(box)) is not None]
        evidence[f"n_column_{key}"] = len(floors)
        if floors:
            evidence[f"median_column_gap_{key}"] = round(statistics.median(floors), 3)
        if ground_gaps:
            gap = statistics.median(ground_gaps)
            evidence[f"median_ground_gap_{key}"] = round(gap, 3)
            # Both must agree: the ring ground and the lowest points under the box itself.
            column = statistics.median(floors) if len(floors) >= MIN_FLAG_BOXES else 0.0
            if (len(ground_gaps) >= MIN_FLAG_BOXES and abs(gap) > GROUND_GAP_M
                    and abs(column) > GROUND_GAP_M and gap * column > 0):
                evidence[f"ground_gap_alert_{key}"] = round(gap, 3)
                flag = True
    return {"flag": flag, "type": "L-Z" if flag else "L-NONE", "evidence": evidence}


def inside_size_table(box):
    return all(low <= box[axis] <= high for axis, (low, high) in zip("lwh", SIZES[box["label"]]))


def batch_rule_size(lot, ctx):
    """Summarize dimensions by class and flag medians outside Table 4.3."""
    evidence, flag = {}, False
    for cls, bounds in SIZES.items():
        boxes = [box for box in lot if box["label"] == cls]
        if not boxes:
            continue
        key = cls.lower()
        medians = {axis: statistics.median(box[axis] for box in boxes) for axis in "lwh"}
        evidence[f"median_size_{key}"] = {axis: round(value, 3) for axis, value in medians.items()}
        evidence[f"n_size_{key}"] = len(boxes)
        evidence[f"in_table_4_3_{key}"] = round(sum(map(inside_size_table, boxes)) / len(boxes), 3)
        for axis, (low, high) in zip("lwh", bounds):
            if len(boxes) >= MIN_FLAG_BOXES and not low <= medians[axis] <= high:
                evidence[f"{key}_{axis}_bounds"] = [low, high]
                flag = True
    return {"flag": flag, "type": "L-SIZE" if flag else "L-NONE", "evidence": evidence}


def batch_rule_xy(lot, ctx):
    """Offset from each box centre to the mean of its inside points (points minus box).
    Car is reported only: LiDAR sees the side facing the sensor, so a Car's point centre sits
    0.9-1.2 m off its box centre in every lot. Cyclist and Pedestrian are small enough to be fair."""
    evidence, flag = {}, False
    by_class = {}
    for box in lot:
        points = ctx.points_in(box)
        if len(points) < 5:
            continue
        x, y = points[:, :2].mean(axis=0, dtype=float)
        by_class.setdefault(box["label"], []).append((float(x) - box["x"], float(y) - box["y"]))
    for cls in SIZES:
        offsets = by_class.get(cls, [])
        key = cls.lower()
        evidence[f"n_points_center_{key}"] = len(offsets)
        if not offsets:
            continue
        dx = statistics.median(x for x, _ in offsets)
        dy = statistics.median(y for _, y in offsets)
        evidence[f"median_points_dx_{key}"] = round(dx, 3)
        evidence[f"median_points_dy_{key}"] = round(dy, 3)
        evidence[f"median_points_center_offset_{key}"] = round(
            statistics.median(math.hypot(x, y) for x, y in offsets), 3)
    small = [o for cls in XY_SMALL_CLASSES for o in by_class.get(cls, [])]
    evidence["n_points_center_small"] = len(small)
    if small:
        dx = statistics.median(x for x, _ in small)
        dy = statistics.median(y for _, y in small)
        evidence["median_points_dx_small"] = round(dx, 3)
        evidence["median_points_dy_small"] = round(dy, 3)
        evidence["median_points_shift_small"] = round(math.hypot(dx, dy), 3)
        # fix_lot.py moves boxes towards the points: --dx dx --dy dy (an underestimate when the shift
        # pushes points out of the box: re-run after the fix and repeat until the shift is near 0).
        flag = len(small) >= MIN_FLAG_BOXES and math.hypot(dx, dy) > XY_SMALL_M
    return {"flag": flag, "type": "L-XY" if flag else "L-NONE", "evidence": evidence}


def batch_rule_yaw(lot, ctx):
    """Compare each Cyclist to the nearest Car in the same frame within 8 m."""
    cyclists = [box for box in lot if box["label"] == "Cyclist"]
    eligible = reversed_count = aligned_count = 0
    for box in cyclists:
        cars = (car for car in ctx.neighbors(box, 8.0) if car["label"] == "Car")
        nearest = min(cars, key=lambda car: math.hypot(car["x"] - box["x"], car["y"] - box["y"]),
                      default=None)
        if nearest is None:
            continue
        eligible += 1
        delta = abs(math.remainder(box["yaw"] - nearest["yaw"], math.tau))
        reversed_count += delta > math.radians(135)
        aligned_count += delta < math.radians(45)
    rate = reversed_count / eligible if eligible else None
    evidence = {"n_cyclist": len(cyclists), "n_cyclist_with_near_car": eligible, "n_reversed": reversed_count,
                "n_aligned": aligned_count}
    if rate is not None:
        evidence["cyclist_reversed_vs_nearest_car"] = round(rate, 3)
    share = reversed_count / (reversed_count + aligned_count) if reversed_count + aligned_count else None
    if share is not None:
        evidence["reversed_share_of_reversed_or_aligned"] = round(share, 3)
    # Real traffic has Cyclists both ways; a flipped class shows many more reversed than aligned.
    flag = (eligible >= MIN_CLASS_BOXES and rate >= YAW_REVERSED_RATE
            and share is not None and share >= YAW_FLIP_SHARE)
    return {"flag": flag, "type": "L-YAW" if flag else "L-NONE", "evidence": evidence}


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(map(inside_size_table, group))
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def peer_medians(name, all_evidence):
    """Summarize the same metrics in other lots with measurements."""
    peers = {}
    for key in all_evidence[name]:
        if not key.startswith(PEER_METRICS):
            continue
        values = [evidence[key] for lot, evidence in all_evidence.items() if lot != name and key in evidence]
        if not values:
            continue
        if isinstance(values[0], dict):
            median = {axis: round(statistics.median(value[axis] for value in values), 3) for axis in "lwh"}
        else:
            median = round(statistics.median(values), 3)
        peers[key] = {"n_lots": len(values), "median": median}
    return peers


def class_count(evidence, key, cls):
    return evidence.get(f"{key}_{cls.lower()}", 0)


def peer_values(name, all_evidence, metric, count_key, cls):
    """Values of one metric in the other lots that measured the class on enough boxes."""
    return [evidence[metric] for lot, evidence in all_evidence.items()
            if lot != name and metric in evidence and class_count(evidence, count_key, cls) >= MIN_CLASS_BOXES]


def peer_alerts(name, all_evidence):
    """Compare one lot with the other lots on ground gap, size and share inside Table 4.3.
    Every class with >= MIN_CLASS_BOXES boxes is compared; an alert from a class with fewer than
    MIN_FLAG_BOXES boxes is kept with "weak": true and does not flag the lot."""
    evidence, alerts = all_evidence[name], []
    for cls in SIZES:
        key = cls.lower()
        n = class_count(evidence, "n_size", cls)
        if n < MIN_CLASS_BOXES:
            continue
        weak = n < MIN_FLAG_BOXES
        if class_count(evidence, "n_ground", cls) >= MIN_CLASS_BOXES and f"median_ground_gap_{key}" in evidence:
            peers = peer_values(name, all_evidence, f"median_ground_gap_{key}", "n_ground", cls)
            if len(peers) >= PEER_MIN_LOTS:
                value, peer = evidence[f"median_ground_gap_{key}"], statistics.median(peers)
                if abs(value - peer) > PEER_BASE_M:
                    alerts.append({"type": "L-Z", "class": cls, "metric": f"median_ground_gap_{key}",
                                   "value": value, "peer_median": round(peer, 3),
                                   "diff_m": round(value - peer, 3), "n_peer_lots": len(peers), "weak": weak})
        peers = peer_values(name, all_evidence, f"median_size_{key}", "n_size", cls)
        if len(peers) >= PEER_MIN_LOTS:
            ratios = {axis: round(evidence[f"median_size_{key}"][axis] / statistics.median(p[axis] for p in peers), 3)
                      for axis in "lwh"}
            evidence[f"size_ratio_vs_peers_{key}"] = ratios
            for axis in "lwh":
                if abs(ratios[axis] - 1) > PEER_SIZE_RATIO:
                    # all three ratios side by side: one shared factor suggests a lot-wide scale,
                    # unequal ratios suggest a different scene or class mix.
                    alerts.append({"type": "L-SIZE", "class": cls, "metric": f"median_size_{key}.{axis}",
                                   "value": evidence[f"median_size_{key}"][axis],
                                   "ratio": ratios[axis], "ratios_lwh": ratios,
                                   "n_peer_lots": len(peers), "weak": weak})
        peers = peer_values(name, all_evidence, f"in_table_4_3_{key}", "n_size", cls)
        if len(peers) >= PEER_MIN_LOTS:
            value, peer = evidence[f"in_table_4_3_{key}"], statistics.median(peers)
            if peer - value > PEER_IN_TABLE_DROP:
                alerts.append({"type": "L-SIZE", "class": cls, "metric": f"in_table_4_3_{key}",
                               "value": value, "peer_median": round(peer, 3), "diff": round(value - peer, 3),
                               "n_peer_lots": len(peers), "weak": weak})
    return alerts


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    all_evidence, all_entries = {}, {}
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        codes = Counter()
        for box in boxes:
            box_codes = set()
            for rule_name, rule in box_rules:
                for code in rule(box, ctx):
                    flags.append((name, box["frame"], box["box_id"], box["label"], code, rule_name))
                    box_codes.add(code)
            codes.update((box["label"], code) for code in box_codes)
        class_counts = Counter(box["label"] for box in boxes)
        measured_codes = sorted(set(BOX_CODES) | {code for _, code in codes})
        evidence = {
            "n_boxes": len(boxes),
            "box_flags_by_class": {
                cls: {"n_boxes": count, "codes": {
                    code: {"n": codes[cls, code], "rate": round(codes[cls, code] / count, 3)}
                    for code in measured_codes
                }}
                for cls, count in sorted(class_counts.items())
            },
        }
        entries = []
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            evidence.update(result.get("evidence", {}))
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"], "rule": rule_name,
                                "evidence": evidence})
        all_entries[name] = entries
        all_evidence[name] = evidence
        table.extend(class_table(name, boxes))
    comparisons = {name: peer_medians(name, all_evidence) for name in all_evidence}
    alerts = {name: peer_alerts(name, all_evidence) for name in all_evidence}
    for name, evidence in all_evidence.items():
        evidence["other_lot_medians"] = comparisons[name]
        evidence["peer_alerts"] = alerts[name]
        entries = all_entries[name]
        strong = {alert["type"] for alert in alerts[name] if not alert["weak"]}
        for kind in sorted(strong - {e["type"] for e in entries}):
            entries.append({"lot": name, "flag": True, "type": kind, "rule": "peer_compare", "evidence": evidence})
    # The same alert type in most lots points at the model (H5), not at one lot: say so in the evidence.
    lots_by_type = Counter(kind for entries in all_entries.values() for kind in {e["type"] for e in entries})
    for name, evidence in all_evidence.items():
        evidence["same_alert_in_lots"] = {e["type"]: lots_by_type[e["type"]] for e in all_entries[name]}
        evidence["model_wide_alerts"] = sorted(kind for kind in evidence["same_alert_in_lots"]
                                               if lots_by_type[kind] >= MODEL_WIDE_LOTS)
        report.extend(all_entries[name] or [{"lot": name, "flag": False, "type": "L-NONE", "evidence": evidence}])
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
