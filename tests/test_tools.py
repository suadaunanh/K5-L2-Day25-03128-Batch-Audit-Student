"""Selftest of the Day 25 student tools on six synthetic lots: no VF data needed.

Run: python -m unittest discover tests
"""

import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
FRAMES = ("s01f00", "s01f20", "s02f00", "s02f20")
CAR_X = (10.0, 20.0, -12.0)
AUDIT_FIELDS = "lot,frame,box_id,class,pass,reviewer,opened,code,level,scope,fixed,note".split(",")


def scene():
    """Flat ground at z=-1.7 plus three solid cars along the x axis."""
    rng = np.random.default_rng(0)
    ground = np.c_[rng.uniform(-30, 30, (20000, 2)), np.full(20000, -1.7)]
    cars = [np.c_[rng.uniform(cx - 2.2, cx + 2.2, 800), rng.uniform(-0.9, 0.9, 800),
                  rng.uniform(-1.7, -0.2, 800)] for cx in CAR_X]
    pts = np.vstack([ground, *cars])
    return np.c_[pts, np.zeros(len(pts))].astype("<f4")


def lot_doc(name, lift=0.0):
    box = {"y": 0.0, "length": 4.4, "width": 1.8, "height": 1.5, "yaw": 0.0, "label": "Car", "score": 0.9}
    frames = {f: [dict(box, x=x, z=-0.95 + lift) for x in CAR_X] for f in FRAMES}
    return {"meta": {"lot": name}, "frames": frames}


def run(*args, check=True):
    return subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True, check=check, cwd=ROOT)


class ToolTest(unittest.TestCase):
    LIFTED = "lo5"

    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp())
        cls.data = cls.tmp / "data"
        cloud = scene()
        for i in range(1, 7):
            name = f"lo{i}"
            lidar = cls.data / name / "lidar"
            lidar.mkdir(parents=True)
            for frame in FRAMES:
                cloud.tofile(lidar / f"{frame}.bin")
            doc = lot_doc(name, lift=0.6 if name == cls.LIFTED else 0.0)
            (cls.data / name / "prelabel.json").write_text(json.dumps(doc), encoding="utf-8")
        cls.out = cls.tmp / "ket-qua"
        cls.out.mkdir()

    def batch(self, out, fixed=None):
        args = [ROOT / "src" / "batch_checks.py", self.data, "--out", out, "--flags", self.tmp / "flags.csv"]
        run(*args, *(["--fixed", fixed] if fixed else []))
        return {e["lot"]: e for e in json.loads(out.read_text(encoding="utf-8"))}

    def test_starter_flags_only_the_lifted_lot(self):
        report = self.batch(self.tmp / "report.json")
        self.assertEqual(sorted(report), [f"lo{i}" for i in range(1, 7)])
        for name, entry in report.items():
            self.assertEqual(entry["type"], "L-Z" if name == self.LIFTED else "L-NONE", name)
            self.assertEqual(entry["flag"], name == self.LIFTED, name)
        clean = report["lo1"]["evidence"]
        self.assertEqual(clean["in_table_4_3_car"], 1.0)
        self.assertEqual(clean["box_flags_by_class"]["Car"]["codes"]["E2"], {"n": 0, "rate": 0.0})
        self.assertEqual(report[self.LIFTED]["evidence"]["other_lot_medians"]["median_base_car"],
                         {"n_lots": 5, "median": -1.7})
        self.assertIn("median_base_car", report[self.LIFTED]["evidence"])
        with (self.tmp / "flags.csv").open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        self.assertTrue(rows and all(r["lot"] == self.LIFTED and r["code"] == "E2" for r in rows))

    def test_fix_lot_then_recheck_clears_the_flag(self):
        fixed = self.tmp / "fixed"
        fixed.mkdir()
        target = fixed / f"{self.LIFTED}_fixed.json"
        run(SCRIPTS / "fix_lot.py", self.data / self.LIFTED / "prelabel.json", "--out", target, "--dz", "-0.6")
        doc = json.loads(target.read_text(encoding="utf-8"))
        self.assertEqual(set(doc["frames"]), set(FRAMES))
        self.assertAlmostEqual(doc["frames"][FRAMES[0]][0]["z"], -0.95, places=6)
        self.assertNotEqual(run(SCRIPTS / "fix_lot.py", self.data / self.LIFTED / "prelabel.json",
                                "--out", target, "--dz", "-0.6", check=False).returncode, 0)
        report = self.batch(self.tmp / "report_fixed.json", fixed=fixed)
        self.assertTrue(all(e["type"] == "L-NONE" for e in report.values()))

    def test_fix_lot_keeps_fields_outside_the_requested_correction(self):
        lot = self.tmp / "fix_input.json"
        out = self.tmp / "fix_output.json"
        doc = lot_doc("lo1")
        first, second, third = doc["frames"][FRAMES[0]]
        first.update(x=10.123456, width=1.876543, yaw=6.123456, pp_id="first")
        lot.write_text(json.dumps(doc), encoding="utf-8")
        fix_lot = ROOT / "src" / "fix_lot.py"
        result = run(fix_lot, lot, "--out", out, "--only", f"{FRAMES[0]}:p1",
                     "--drop", f"{FRAMES[0]}:p2", "--dz", "0.25")
        fixed = json.loads(out.read_text(encoding="utf-8"))
        self.assertEqual(fixed["frames"][FRAMES[0]], [dict(first, z=-0.7), third])
        self.assertEqual(fixed["frames"][FRAMES[1]], doc["frames"][FRAMES[1]])
        self.assertIn("sửa 1 box, xóa 1 box", result.stderr)
        result = run(fix_lot, lot, "--out", out, "--force", "--scale-l", "nan", check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(json.loads(out.read_text(encoding="utf-8")), fixed)

    def test_yaw_uses_spatially_nearest_car_and_only_eligible_cyclists(self):
        fixed = self.tmp / "yaw"
        fixed.mkdir()
        doc = lot_doc("lo1")
        cyclist = {"label": "Cyclist", "length": 1.8, "width": 0.6, "height": 1.5,
                   "y": 0, "z": -0.95, "yaw": 3.14159}
        for boxes in doc["frames"].values():
            boxes.extend([dict(cyclist, x=x) for x in (12, 13, 40, 42, 44, 46, 48)])
            # The farther Car agrees with the Cyclist's yaw.
            boxes[1]["yaw"] = cyclist["yaw"]
        (fixed / "lo1_fixed.json").write_text(json.dumps(doc), encoding="utf-8")
        entries = self.tmp / "yaw_report.json"
        run(ROOT / "src" / "batch_checks.py", self.data, "--fixed", fixed, "--out", entries)
        yaw_entry = next(e for e in json.loads(entries.read_text(encoding="utf-8"))
                         if e["lot"] == "lo1" and e["type"] == "L-YAW")
        self.assertEqual(yaw_entry["evidence"]["n_cyclist"], 28)
        self.assertEqual(yaw_entry["evidence"]["n_cyclist_with_near_car"], 8)
        self.assertEqual(yaw_entry["evidence"]["cyclist_reversed_vs_nearest_car"], 1.0)

    def test_peer_compare_flags_a_scale_inside_table_4_3(self):
        fixed = self.tmp / "scaled"
        fixed.mkdir()
        doc = lot_doc("lo2")
        for boxes in doc["frames"].values():
            for box in boxes:  # 4.4 x 1.8 x 1.5 -> 5.06 x 2.07 x 1.725, still inside Table 4.3
                box.update(length=box["length"] * 1.15, width=box["width"] * 1.15, height=box["height"] * 1.15)
        (fixed / "lo2_fixed.json").write_text(json.dumps(doc), encoding="utf-8")
        report = self.tmp / "scaled_report.json"
        run(ROOT / "src" / "batch_checks.py", self.data, "--fixed", fixed, "--out", report)
        entries = json.loads(report.read_text(encoding="utf-8"))
        size = [e for e in entries if e["type"] == "L-SIZE"]
        self.assertEqual([e["lot"] for e in size], ["lo2"])
        self.assertEqual(size[0]["rule"], "peer_compare")
        alerts = {a["metric"]: a for a in size[0]["evidence"]["peer_alerts"] if a["type"] == "L-SIZE"}
        self.assertEqual(alerts["median_size_car.l"]["ratio"], 1.15)
        self.assertEqual(size[0]["evidence"]["model_wide_alerts"], [])
        # The lifted lot keeps its single L-Z alert; no other lot is flagged.
        flagged = sorted((e["lot"], e["type"]) for e in entries if e["flag"])
        self.assertEqual(flagged, [("lo2", "L-SIZE"), (self.LIFTED, "L-Z")])

    def test_qc_draw_is_seeded_and_covers_every_lot(self):
        first, second = self.tmp / "qc1.csv", self.tmp / "qc2.csv"
        run(SCRIPTS / "qc_sample.py", "draw", self.data, "--group", "N07", "--out", first)
        run(SCRIPTS / "qc_sample.py", "draw", self.data, "--group", "N07", "--out", second)
        self.assertEqual(first.read_text(encoding="utf-8"), second.read_text(encoding="utf-8"))
        with first.open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        self.assertGreaterEqual(len(rows), 60)
        for i in range(1, 7):
            self.assertGreaterEqual(sum(r["lot"] == f"lo{i}" for r in rows), 8)
        for row in rows:
            row.update(reviewer='A', code='OK')
        lot = [r for r in rows if r["lot"] == "lo1"]
        lot[0].update(reviewer="A", code="E1", level="nang")  # one scattered box error
        for r in [r for r in rows if r["lot"] == "lo2"][:4]:  # the same error on half the sample
            r.update(reviewer="A", code="e2", level="chinh")
        with first.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, rows[0].keys())
            writer.writeheader()
            writer.writerows(rows)
        summary = run(SCRIPTS / "qc_sample.py", "summary", first).stdout
        verdict = {line.split(" | ")[0]: line.rsplit(" | ", 1)[1] for line in summary.splitlines()[1:]}
        self.assertEqual((verdict["lo1"], verdict["lo2"], verdict["lo3"]), ("Release", "Rework", "Release"))
        self.assertIn("E2 4/", next(line for line in summary.splitlines() if line.startswith("lo2 ")))

    def test_audit_report_counts_openings_only(self):
        log = self.tmp / "audit_log.csv"
        rows = [dict.fromkeys(AUDIT_FIELDS, "") | {"lot": "lo1", "frame": FRAMES[0], "box_id": f"p{k}",
                                                   "class": "Car", "pass": "2", "reviewer": "A",
                                                   "opened": "Y" if k < 3 else "N", "code": "E2" if k == 1 else "OK"}
                for k in range(1, 6)]
        with log.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, AUDIT_FIELDS)
            writer.writeheader()
            writer.writerows(rows)
        result = json.loads(run(SCRIPTS / "audit_report.py", log).stdout)
        self.assertEqual((result["opened"], result["budget_left"]), (2, 38))
        self.assertEqual(result["code_by_lot"], {"lo1|E2": 1})

    def test_labkit_checks_files_per_checkpoint(self):
        empty = self.tmp / "empty"
        empty.mkdir()
        self.assertEqual(run("-m", "labkit", "--checkpoint", "plan", "--out-dir", empty, check=False).returncode, 1)
        plan = self.tmp / "plan"
        plan.mkdir()
        (plan / "audit_plan.md").write_text("# Kế hoạch\n", encoding="utf-8")
        self.assertEqual(run("-m", "labkit", "--checkpoint", "plan", "--out-dir", plan, check=False).returncode, 0)
        self.assertEqual(run("-m", "labkit", "--checkpoint", "script", "--out-dir", plan, check=False).returncode, 1)


if __name__ == "__main__":
    unittest.main()
