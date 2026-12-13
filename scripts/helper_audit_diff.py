"""So sánh hai snapshot và in dòng audit, hoặc rà một snapshot theo checks.py.

Hai lệnh:

  diff   So sánh snapshot trước/sau. Hộp được khớp theo tâm 3D (kèm lớp) nên
         vẫn đúng khi CVAT đánh lại ID. In các dòng lỗi đã sửa theo đúng 13 cột
         của audit_log, sẵn sàng rà tay rồi dán vào audit log.

  check  Chạy checks.py trên một snapshot và in (frame, box_id, luật, mã lỗi,
         độ lệch) kèm gợi ý theo guideline_v1.md, để người làm K1/K2 sửa nhanh.

Script chỉ đọc dữ liệu. Nó không ghi vào audit log hay snapshot nào.
"""

import argparse
import csv
import importlib.util
import math
from pathlib import Path
import sys


AUDIT_FIELDS = ("round", "lat", "frame", "box_id", "class", "tac_gia", "nguoi_kiem",
                "luot", "ma_loi", "muc", "da_sua", "nguon_loi", "ghi_chu")

# Gợi ý thao tác theo từng luật, bám guideline_v1.md.
GUIDE = {
    "R_DAY": "[R-NHOM-04] Căn đáy z_đáy = z - h/2 chạm mặt đường ở góc Side; lệch > 0,30 m là E2 chính",
    "R_GROUND_CLIP": "[R-NHOM-04] Đáy đang lún dưới mặt đường; nâng hộp lên hoặc chỉnh h",
    "R_SIZE": "[R-NHOM-06] Chỉnh l/w/h về dải chuẩn lớp; giữ l >= w cho Car/Truck/Bus/Cyclist",
    "R_PTS": "[R-NHOM-02] Thưa điểm: đối chiếu camera, đủ căn cứ cho lớp/vị trí/biên thì giữ",
    "R_OCC_PTS": "[R-NHOM-01] occluded=0 nhưng thưa điểm: bật occluded=1 hoặc xóa hộp ma",
    "R_OVERLAP": "[R-NHOM-06] Hai tâm cách nhau < 0,8 m ở cùng độ cao: gộp hoặc xóa hộp ma",
}


def load_checks(path):
    spec = importlib.util.spec_from_file_location("checks_under_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_rows(path):
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def as_box(row):
    box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
    return dict(box, frame=row["frame"], id=row["id"], cls=row["class"],
                occluded=row.get("occluded", "0") == "1")


def center(box):
    return box["x"], box["y"], box["z"]


def match_boxes(before, after, tol):
    """Ghép từng hộp của bản sau với hộp gần nhất của bản trước trong cùng frame.

    Chỉ dùng tâm 3D nên không phụ thuộc ID. Trả về danh sách (trước, sau) và
    danh sách hộp chỉ có ở một bên.
    """
    by_frame = {}
    for row in before:
        by_frame.setdefault(row["frame"], []).append(as_box(row))
    pairs, matched = [], set()
    for row in after:
        new = as_box(row)
        best, best_d = None, tol
        for old in by_frame.get(new["frame"], []):
            if old["id"] in matched:
                continue
            d = math.dist(center(old), center(new))
            if d <= best_d:
                best, best_d = old, d
        if best is None:
            pairs.append((None, new))
        else:
            matched.add(best["id"])
            pairs.append((best, new))
    old_left = [as_box(r) for r in before if as_box(r)["id"] not in matched]
    return pairs, old_left


def describe_changes(old, new):
    """Mô tả ngắn gọn những trường đã đổi, kèm số cũ -> số mới."""
    notes = []
    if old["cls"] != new["cls"]:
        notes.append(f"lớp {old['cls']} -> {new['cls']}")
    for axis, name in (("z", "z"), ("l", "l"), ("w", "w"), ("h", "h"), ("yaw", "yaw")):
        if abs(old[axis] - new[axis]) > 1e-6:
            notes.append(f"{name} {old[axis]:.3f} -> {new[axis]:.3f}")
    if abs(old["x"] - new["x"]) > 1e-6 or abs(old["y"] - new["y"]) > 1e-6:
        notes.append(f"xy lệch {math.hypot(new['x'] - old['x'], new['y'] - old['y']):.3f} m")
    if old["occluded"] != new["occluded"]:
        notes.append(f"occluded {int(old['occluded'])} -> {int(new['occluded'])}")
    return notes


def code_for(old, new):
    """Suy mã lỗi từ kiểu thay đổi, theo thứ tự ưu tiên của guideline."""
    if old["cls"] != new["cls"]:
        pair = {old["cls"], new["cls"]}
        return "E4" if pair <= {"Car", "Truck", "Bus"} else "E4"
    if abs(old["yaw"] - new["yaw"]) > 1e-6:
        return "E1"
    if any(abs(old[a] - new[a]) > 1e-6 for a in ("l", "w", "h")):
        return "E3"
    if abs(old["z"] - new["z"]) > 1e-6:
        return "E2"
    if old["occluded"] != new["occluded"]:
        return "E8"
    return "E7"


def severity(code, new, ground=None):
    if code == "E2" and ground is not None:
        return "nang" if abs(new["z"] - new["h"] / 2 - ground) > 0.6 else "chinh"
    if code == "E1":
        return "nang"
    if code == "E4":
        return "chinh"
    return "chinh"


def cmd_diff(args):
    # Lượt 2 kiểm bản T của tác giả; lượt 3 kiểm bản K1.
    source = "T" if args.luot == "2" else "K1"
    before = read_rows(args.before)
    after = read_rows(args.after)
    pairs, removed = match_boxes(before, after, args.tol)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(AUDIT_FIELDS)
    count = 0
    for old, new in pairs:
        if old is None:
            writer.writerow((args.round, args.lat, new["frame"], new["id"], new["cls"],
                             args.author, args.reviewer, args.luot, "E5", "chinh", "khong",
                             "K1", "hộp được vẽ thêm, cần xác nhận vật có thật"))
            count += 1
            continue
        notes = describe_changes(old, new)
        if not notes:
            continue
        code = code_for(old, new)
        writer.writerow((args.round, args.lat, new["frame"], new["id"], new["cls"],
                         args.author, args.reviewer, args.luot, code,
                         severity(code, new), "co", source,
                         "; ".join(notes)))
        count += 1
    for old in removed:
        writer.writerow((args.round, args.lat, old["frame"], old["id"], old["cls"],
                         args.author, args.reviewer, args.luot, "E6", "chinh", "co",
                         source,
                         "hộp đã bị xóa, cần xác nhận là hộp ma"))
        count += 1
    print(f"# {count} dòng lỗi đã sửa (khớp theo tâm, tol {args.tol} m)", file=sys.stderr)


def deviations(checks, box, ctx):
    """Tính độ lệch cho từng luật của checks.py. Chỉ trả các mục đang bị cờ."""
    out = []
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    if ground is not None and abs(bottom - ground) > 0.3:
        out.append(("R_DAY", "E2", f"đáy {bottom:+.2f} m, mặt đất {ground:+.2f} m, lệch {bottom - ground:+.3f} m"))
    if ground is not None and (ground - bottom) > 0.3:
        out.append(("R_GROUND_CLIP", "E2", f"đáy thấp hơn đất {ground - bottom:.3f} m"))
    bounds = ctx.size_range(box["cls"])
    bad = []
    for axis, (low, high) in zip(("l", "w", "h"), bounds):
        if not low <= box[axis] <= high:
            side = "dưới" if box[axis] < low else "trên"
            bad.append(f"{axis}={box[axis]:.3f} {side} ngưỡng {low if box[axis] < low else high:.3f}")
    if bad:
        out.append(("R_SIZE", "E3", "; ".join(bad)))
    n_pts = len(ctx.points_in_box(box))
    if n_pts < 5:
        out.append(("R_PTS", "E6", f"{n_pts} điểm trong hộp"))
        if not box["occluded"]:
            out.append(("R_OCC_PTS", "E8", f"{n_pts} điểm nhưng occluded=0"))
    for other in ctx.neighbors(box, math.hypot(box["l"], box["w"]) * 0.5 + 10.0):
        iou = checks._bev_iou(box, other)
        if iou > 0.3:
            out.append(("R_OVERLAP", "E6", f"IoU {iou:.2f} với hộp {other['id']}"))
            break
    return out


def cmd_check(args):
    checks = load_checks(args.checks)
    boxes = checks.load_snapshot(args.snapshot)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("frame", "box_id", "class", "luat", "ma_loi", "do_lech", "goi_y"))
    total = 0
    for frame, rows in boxes.items():
        ctx = checks.Context(checks.load_points(args.data_vf, frame), rows)
        for box in rows:
            for rule, code, detail in deviations(checks, box, ctx):
                writer.writerow((frame, box["id"], box["cls"], rule, code, detail,
                                 GUIDE.get(rule, "")))
                total += 1
    summary = {"cuboid": sum(map(len, boxes.values())), "co": total}
    print(f"# {summary}", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("diff", help="So sánh hai snapshot và in dòng audit 13 cột")
    d.add_argument("before", type=Path)
    d.add_argument("after", type=Path)
    d.add_argument("--round", default="1")
    d.add_argument("--lat", required=True)
    d.add_argument("--author", required=True, help="Bí danh tác giả, ví dụ A")
    d.add_argument("--reviewer", required=True, help="Bí danh người kiểm, ví dụ B")
    d.add_argument("--luot", default="2", choices=("2", "3"))
    d.add_argument("--tol", type=float, default=0.6, help="Bán kính khớp tâm, mặc định 0.6 m")
    d.set_defaults(func=cmd_diff)

    c = sub.add_parser("check", help="Rà một snapshot bằng checks.py")
    c.add_argument("snapshot", type=Path)
    c.add_argument("--checks", type=Path, default=Path("ket-qua/checks.py"))
    c.add_argument("--data-vf", type=Path, required=True)
    c.set_defaults(func=cmd_check)

    args = parser.parse_args()
    try:
        args.func(args)
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
