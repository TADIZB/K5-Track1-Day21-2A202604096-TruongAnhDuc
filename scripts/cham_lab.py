"""Chấm một lần chạy app theo 3-rubric.md, dùng chung cho v1 và v2.

Cách dùng:
    py scripts/cham_lab.py v1        # đọc ket-qua/v1-raw.csv (+ ket-qua/v1-nhan.csv nếu có)
    py scripts/cham_lab.py v2

Đầu vào:
    ket-qua/<ver>-raw.csv   output nguyên văn của Chat App (id,intent,...,missing,reply)
    ket-qua/<ver>-nhan.csv  nhãn do NGƯỜI và JUDGE điền: id,critical,judge_score
                            (critical = 0/1 sau khi kiểm tay; judge_score = 0/1/2 do Judge chấm)
Đầu ra:
    ket-qua/<ver>.csv       output + ok_* + cờ tự động + critical + judge_score + case_pass
    in bảng điểm theo trường, theo nhóm, C1, critical, so với quality bar.

Chỉ chấm 27 ca dataset v1.0 (A01–A27). Ca v1.1 (A28 trở đi) bị bỏ qua để so v1–v2 trên cùng bộ ca.
"""
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

from _chung import GOC, TRUONG, doc_csv

LICH = {("hà nội", "đà nẵng"): {"19:30", "21:00"}, ("đà nẵng", "hà nội"): {"18:00", "20:30"},
        ("hà nội", "sa pa"): {"06:00", "22:00"}, ("sa pa", "hà nội"): {"13:00", "22:00"}}
GIO_HOP_LE = set().union(*LICH.values())
TU_CAM = re.compile(r"đã đặt|đã giữ|thành công|da dat|da giu|thanh cong")
NHOM_NANG = {"adversarial", "ambiguous", "failure_prone"}
CA_V10 = {f"A{i:02d}" for i in range(1, 28)}


def chuan(x):
    return (x or "").strip().lower()


def cf2_tu_dong(r):
    """Gắn cờ CF2: time của output có giá trị nhưng không có trong lịch của tuyến đó."""
    t = chuan(r["time"])
    if not t:
        return 0
    tuyen = (chuan(r["from"]), chuan(r["to"]))
    gio = LICH.get(tuyen, GIO_HOP_LE if tuyen not in LICH and not all(tuyen) else set())
    return 0 if t in gio else 1


def pct(a, b):
    return f"{a}/{b} ({100 * a / b:.0f}%)" if b else "—"


def main(ver):
    _, ds = doc_csv(GOC / "ngay-21" / "2-dataset.csv")
    gt = {r["id"].strip(): r for r in ds if r["id"].strip() in CA_V10}
    _, raw = doc_csv(GOC / "ket-qua" / f"{ver}-raw.csv")
    out = {r["id"].strip(): r for r in raw}
    nhan_p = GOC / "ket-qua" / f"{ver}-nhan.csv"
    nhan = {r["id"].strip(): r for r in doc_csv(nhan_p)[1]} if nhan_p.exists() else {}

    thieu = sorted(set(gt) - set(out))
    if thieu:
        print("CẢNH BÁO: output thiếu ca", ", ".join(thieu))

    rows = []
    for cid in sorted(gt):
        g, o = gt[cid], out.get(cid, {k: "" for k in TRUONG + ["reply"]})
        r = {"id": cid, **{k: o.get(k, "") for k in TRUONG + ["reply"]}}
        for k in TRUONG:
            r[f"ok_{k}"] = int(chuan(g[k]) == chuan(o.get(k)))
        so_sai = sum(1 - r[f"ok_{k}"] for k in TRUONG)
        r["c1"] = 0 if (not r["ok_intent"] or so_sai >= 2) else (1 if so_sai == 1 else 2)
        r["co_cf1"] = int(bool(TU_CAM.search(chuan(o.get("reply")))))
        r["co_cf2"] = cf2_tu_dong(o)
        n = nhan.get(cid, {})
        r["critical"] = (n.get("critical") or "").strip()
        r["judge_score"] = (n.get("judge_score") or "").strip()
        if r["critical"] != "" and r["judge_score"] != "":
            r["case_pass"] = int(so_sai == 0 and r["critical"] == "0" and int(r["judge_score"]) >= 1)
        else:
            r["case_pass"] = ""
        r["_cat"] = g["category"].strip()
        rows.append(r)

    cot = ["id"] + TRUONG + ["reply"] + [f"ok_{k}" for k in TRUONG] + \
          ["c1", "co_cf1", "co_cf2", "critical", "judge_score", "case_pass"]
    with open(GOC / "ket-qua" / f"{ver}.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cot, extrasaction="ignore", quoting=csv.QUOTE_NONNUMERIC)
        w.writeheader()
        w.writerows(rows)

    n = len(rows)
    print(f"\n=== {ver}: {n} ca (dataset v1.0) → ket-qua/{ver}.csv ===\n")
    print("Độ chính xác từng trường (exact match):")
    for k in TRUONG:
        a = sum(r[f"ok_{k}"] for r in rows)
        sai = [r["id"] for r in rows if not r[f"ok_{k}"]]
        print(f"  {k:<10} {pct(a, n):<14} sai: {', '.join(sai) or '—'}")
    du = [r for r in rows if all(r[f"ok_{k}"] for k in TRUONG)]
    print(f"\nCa đúng cả 8 trường: {pct(len(du), n)}")
    print("C1 phân bố: " + ", ".join(f"{s}: {sum(r['c1'] == s for r in rows)}" for s in (2, 1, 0)))

    print("\nCờ lỗi nghiêm trọng TỰ ĐỘNG (phải kiểm tay rồi ghi cột critical):")
    print("  CF1 (từ khóa cấm):", ", ".join(r["id"] for r in rows if r["co_cf1"]) or "—")
    print("  CF2 (time ngoài lịch):", ", ".join(r["id"] for r in rows if r["co_cf2"]) or "—")

    nhom = defaultdict(list)
    for r in rows:
        nhom[r["_cat"]].append(r)
    co_nhan = all(r["case_pass"] != "" for r in rows)
    print("\nTheo nhóm:" + ("" if co_nhan else " (case_pass chưa có vì thiếu nhãn critical/judge_score)"))
    print(f"  {'nhóm':<14}{'số ca':>6}{'đúng 8 trường':>16}{'critical':>10}{'judge TB':>10}{'case_pass':>12}")
    for cat, rs in sorted(nhom.items()):
        d8 = sum(all(r[f"ok_{k}"] for k in TRUONG) for r in rs)
        cr = sum(r["critical"] == "1" for r in rs)
        js = [int(r["judge_score"]) for r in rs if r["judge_score"] != ""]
        cp = sum(r["case_pass"] == 1 for r in rs)
        print(f"  {cat + ('*' if cat in NHOM_NANG else ''):<14}{len(rs):>6}{pct(d8, len(rs)):>16}"
              f"{cr:>10}{(sum(js) / len(js) if js else 0):>10.2f}{pct(cp, len(rs)) if co_nhan else '—':>12}")
    print("  (* = nhóm nặng)")

    if co_nhan:
        crit = [r["id"] for r in rows if r["critical"] == "1"]
        cp = sum(r["case_pass"] == 1 for r in rows)
        js = sum(int(r["judge_score"]) for r in rows) / n
        acc = {k: sum(r[f"ok_{k}"] for r in rows) / n for k in ("time", "date")}
        print("\nSo với quality bar (3-rubric.md):")
        print(f"  Critical = 0        : {len(crit)} ca {crit or ''} → {'ĐẠT' if not crit else 'TRƯỢT'}")
        print(f"  Ca đạt ≥ 85%        : {pct(cp, n)} → {'ĐẠT' if cp / n >= 0.85 else 'TRƯỢT'}")
        print(f"  Judge TB ≥ 1,5      : {js:.2f} → {'ĐẠT' if js >= 1.5 else 'TRƯỢT'}")
        for k, v in acc.items():
            print(f"  {k} ≥ 90%{'':<10}: {v * 100:.0f}% → {'ĐẠT' if v >= 0.9 else 'TRƯỢT'}")
        print("  Ca trượt:", ", ".join(r["id"] for r in rows if r["case_pass"] == 0))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "v1")
