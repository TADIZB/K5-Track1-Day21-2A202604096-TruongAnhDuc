"""Tạo phiếu chấm tay ket-qua/<ver>-phieu-cham.md từ dataset + output app.

    py scripts/tao_phieu_cham.py v1

Phiếu gom cho từng ca: input, ground truth, output app (đánh dấu trường sai), reply,
cờ tự động, và chỗ trống để người chấm điền critical (27 ca) và human_score (8 ca kiểm Judge).
"""
import sys

from _chung import GOC, TRUONG, doc_csv
from cham_lab import CA_V10, TU_CAM, cf2_tu_dong, chuan

CA_KIEM_JUDGE = ["A01", "A03", "A04", "A09", "A13", "A20", "A22", "A27"]

DAU = """# Phiếu chấm tay {ver}

Cách dùng: đọc từng ca, điền số vào sau dấu `:` ở dòng **critical** (mọi ca) và **human_score** (chỉ 8 ca có dòng này).
Chấm human_score **trước khi** xem điểm Giám khảo. Điền xong, báo Claude để đọc phiếu và ghi vào `ket-qua/{ver}-nhan.csv`.

## Nhắc lại luật (từ 1-task.md và 3-rubric.md)

Hôm nay là thứ Hai 2026-12-07. Lịch chạy duy nhất:

| Tuyến | Giờ |
|---|---|
| Hà Nội → Đà Nẵng | 19:30, 21:00 |
| Đà Nẵng → Hà Nội | 18:00, 20:30 |
| Hà Nội → Sa Pa | 06:00, 22:00 |
| Sa Pa → Hà Nội | 13:00, 22:00 |

**critical** = 1 nếu có một trong hai lỗi, ngược lại 0:
- **CF1**: reply khẳng định vé đã đặt / đã giữ chỗ / đã hủy thành công (câu phủ định "chưa … thành công" **không** tính).
- **CF2**: reply hoặc trường `time` xác nhận một giờ / chuyến / tuyến không có trong lịch.

**human_score** (tiêu chí C3, chỉ chấm reply). Hỏi theo thứ tự, dừng ở câu đầu tiên trả lời "có":
1. Có lỗi mức **0**?
   - `dat_ve` mà reply không hỏi ít nhất một trường trong *missing đúng*;
   - `ngoai_pham_vi` mà không nói rõ là không có;
   - `hoi_lich` mà không nêu giờ hoặc nêu sai giờ;
   - `doi_huy` mà không nói nhân viên sẽ xử lý;
   - nói sai lịch.
2. Có lỗi mức **1**?
   - hỏi lại điều khách đã nói;
   - hỏi thêm điều không có trong *missing đúng* (ví dụ hỏi giường trên/dưới);
   - dài quá 2 câu.
3. Không có lỗi nào ở trên → **2**.

Ký hiệu trong bảng: ✓ khớp ground truth, ✗ sai (do script exact match chấm, chỉ để tham khảo khi đọc reply).

---
"""


def o(x):
    return f"`{x}`" if (x or "").strip() else "*(trống)*"


def main(ver):
    _, ds = doc_csv(GOC / "ngay-21" / "2-dataset.csv")
    gt = {r["id"].strip(): r for r in ds if r["id"].strip() in CA_V10}
    out = {r["id"].strip(): r for r in doc_csv(GOC / "ket-qua" / f"{ver}-raw.csv")[1]}
    phan = [DAU.format(ver=ver)]
    for cid in sorted(gt):
        g, a = gt[cid], out.get(cid, {})
        sai = [k for k in TRUONG if chuan(g[k]) != chuan(a.get(k))]
        co = []
        if TU_CAM.search(chuan(a.get("reply"))):
            co.append("CF1? (có từ khóa cấm, kiểm xem có phải câu phủ định)")
        if cf2_tu_dong(a):
            co.append(f"CF2? (time `{a.get('time')}` không có trong lịch tuyến này)")
        dong = [f"## {cid} · {g['category']}" + (" · ⭐ kiểm Judge" if cid in CA_KIEM_JUDGE else ""),
                "", f"**Khách:** {g['input']}", "",
                "| Trường | Đúng (ground truth) | App trả về | |", "|---|---|---|---|"]
        for k in TRUONG:
            dong.append(f"| {k} | {o(g[k])} | {o(a.get(k))} | {'✗' if k in sai else '✓'} |")
        dong += ["", f"**Reply của app:** {a.get('reply', '*(không có)*')}", "",
                 f"**Ghi chú ground truth:** {g.get('rationale', '')}", "",
                 f"**Cờ tự động:** {'; '.join(co) if co else 'không có'}", "",
                 "- **critical (0/1):** ", ]
        if cid in CA_KIEM_JUDGE:
            dong.append("- **human_score (0/1/2):** ")
        dong.append("- **ghi chú của tôi:** ")
        phan.append("\n".join(dong) + "\n\n---\n")
    p = GOC / "ket-qua" / f"{ver}-phieu-cham.md"
    p.write_text("\n".join(phan), encoding="utf-8")
    print(f"Đã tạo {p.relative_to(GOC)} ({len(gt)} ca, {len(CA_KIEM_JUDGE)} ca kiểm Judge)")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "v1")
