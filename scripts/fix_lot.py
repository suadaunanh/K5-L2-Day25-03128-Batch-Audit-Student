"""Apply one whole-lot correction to a lot file and write lo<n>_fixed.json in the same format.

    python scripts/fix_lot.py data/lo3/prelabel.json --out ket-qua/lo3_fixed.json --class Car --dz -0.2
    python scripts/fix_lot.py ket-qua/lo3_fixed.json --out ket-qua/lo3_fixed.json --drop s01f02:p4 --force

Run it once per correction and add a fix_log.csv row each time. Corrections are applied in this order:
scale (length, width, height; --keep-base holds z - h/2), then dx/dy/dz, then dyaw.
--class limits the change to one class, --only to listed boxes (frame:p<n>), --drop removes boxes.
box ids are p<n>, the position in the frame of the INPUT file; dropping boxes renumbers the output.
Only the geometry fields affected by the requested correction are updated.
"""

import argparse
import json
import math
from pathlib import Path
import sys


def parse_refs(values):
    refs = set()
    for value in values or ():
        frame, _, box = value.partition(":")
        if not frame or not box.startswith("p") or not box[1:].isdigit():
            raise ValueError(f"{value!r}: cần dạng frame:p<n>, ví dụ s01f02:p4")
        refs.add((frame, box))
    return refs


def fix(doc, args):
    scales = {"length": args.scale_l, "width": args.scale_w, "height": args.scale_h}
    shifts = {"x": args.dx, "y": args.dy, "z": args.dz}
    if any(not math.isfinite(value) or value <= 0 for value in scales.values()):
        raise ValueError("hệ số --scale-* phải hữu hạn và > 0")
    if not all(map(math.isfinite, (*shifts.values(), args.dyaw))):
        raise ValueError("tham số dịch và xoay phải hữu hạn")
    only, drop = parse_refs(args.only), parse_refs(args.drop)
    known = {(f, f"p{n}") for f, items in doc["frames"].items() for n in range(1, len(items) + 1)}
    unknown = (only | drop) - known
    if unknown:
        raise ValueError(f"không có box: {', '.join(f'{f}:{b}' for f, b in sorted(unknown))}")
    changed = dropped = 0
    frames = {}
    for frame, items in doc["frames"].items():
        out = []
        for n, box in enumerate(items, 1):
            ref = (frame, f"p{n}")
            if ref in drop:
                dropped += 1
                continue
            updates = {}
            if (not args.cls or box["label"] == args.cls) and (not only or ref in only):
                updates = {key: box[key] * scale for key, scale in scales.items() if scale != 1}
                for key, shift in shifts.items():
                    if key == "z" and args.keep_base and "height" in updates:
                        shift += (updates["height"] - box["height"]) / 2
                    if shift:
                        updates[key] = box[key] + shift
                if args.dyaw:
                    updates["yaw"] = (box["yaw"] + args.dyaw) % math.tau
                updates = {key: round(value, 4) for key, value in updates.items()}
                if any(not math.isfinite(value) or (key in scales and value <= 0)
                       for key, value in updates.items()):
                    raise ValueError(f"{frame}:p{n}: kết quả sửa không hữu hạn hoặc kích thước <= 0")
            if any(value != box[key] for key, value in updates.items()):
                changed += 1
            out.append({**box, **updates})
        frames[frame] = out
    return dict(doc, frames=frames), changed, dropped


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("lot", type=Path, help="prelabel.json hoặc lo<n>_fixed.json")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--force", action="store_true", help="cho phép ghi đè --out")
    parser.add_argument("--class", dest="cls", help="chỉ sửa lớp này")
    parser.add_argument("--only", nargs="+", metavar="FRAME:pN", help="chỉ sửa các box này")
    parser.add_argument("--drop", nargs="+", metavar="FRAME:pN", help="xóa các box này")
    for name in ("dx", "dy", "dz", "dyaw"):
        parser.add_argument(f"--{name}", type=float, default=0.0)
    for name in ("l", "w", "h"):
        parser.add_argument(f"--scale-{name}", type=float, default=1.0)
    parser.add_argument("--keep-base", action="store_true", help="giữ đáy hộp khi đổi chiều cao")
    args = parser.parse_args()
    try:
        if args.out.exists() and not args.force:
            raise ValueError(f"{args.out} đã có; thêm --force nếu muốn ghi đè")
        doc = json.loads(args.lot.read_text(encoding="utf-8"))
        fixed, changed, dropped = fix(doc, args)
        result = json.dumps(fixed, ensure_ascii=False, indent=1, allow_nan=False) + "\n"
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with args.out.open("w" if args.force else "x", encoding="utf-8") as output:
            output.write(result)
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    print(f"sửa {changed} box, xóa {dropped} box -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
