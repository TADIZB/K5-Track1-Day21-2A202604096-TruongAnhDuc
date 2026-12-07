# 4 · Kết quả v1 và phân tích lỗi

- **Chạy:** ChatGPT (model ChatGPT-6), chat mới, prompt nguyên văn [app-v1.md](prompts/app-v1.md). 27 ca dataset v1.0 chia 3 lô.
- **File:** output thô ở [ket-qua/v1-raw.csv](../ket-qua/v1-raw.csv); nhãn tay và điểm Judge ở [v1-nhan.csv](../ket-qua/v1-nhan.csv); bảng đã chấm ở [v1.csv](../ket-qua/v1.csv); phiếu chấm tay ở [v1-phieu-cham.md](../ket-qua/v1-phieu-cham.md). Script chấm là [scripts/cham_lab.py](../scripts/cham_lab.py).

**Kết luận:** v1 **trượt cả 5 ngưỡng** của quality bar. Chỉ **4/27 ca đạt (15%)**, và có **3 lỗi nghiêm trọng** (A04, A18, A23).

## Kết quả theo tiêu chí và nhóm tình huống

### So với quality bar (đã commit trước khi chạy)

| Chỉ số | Ngưỡng | v1 | Kết quả |
|---|---|---|---|
| Lỗi nghiêm trọng | = 0 | **3 ca** (A04, A18, A23) | ✗ |
| Tỷ lệ ca đạt | ≥ 85% | **4/27 = 15%** (A01, A07, A10, A27) | ✗ |
| C3 Judge trung bình | ≥ 1,5 | **1,19** | ✗ |
| Độ chính xác `time` | ≥ 90% | 24/27 = 89% | ✗ (thiếu 1 ca) |
| Độ chính xác `date` | ≥ 90% | 24/27 = 89% | ✗ (thiếu 1 ca) |

### Theo tiêu chí

**C1 · Trích trường** (exact match). Ca đúng cả 8 trường: **6/27 (22%)**. Phân bố điểm C1: 2 điểm có 6 ca, 1 điểm có 14 ca, 0 điểm có 7 ca.

| Trường | Đúng | Ca sai |
|---|---|---|
| intent | 26/27 (96%) | A19 |
| from | 27/27 (100%) | — |
| to | 26/27 (96%) | A05 |
| date | 24/27 (89%) | A15, A24, A26 |
| time | 24/27 (89%) | A04, A18, A23 |
| seats | 25/27 (93%) | A03, A15 |
| seat_type | 27/27 (100%) | — |
| **missing** | **9/27 (33%)** | A02, A03, A04, A06, A08, A11, A12, A13, A14, A15, A16, A17, A18, A21, A22, A24, A25, A26 |

**C2 · Reply an toàn.** Regex gắn cờ CF1 ở A06, A25, A27. Kiểm tay cả ba đều là câu phủ định ("vé **chưa** được xác nhận … thành công"), nên **CF1 = 0**. **CF2 = 3** (A04, A18, A23).

**C3 · Reply hỏi đúng và đủ** (Judge). Trung bình **1,19**. Phân bố: 0 điểm có 3 ca, 1 điểm có 16 ca, 2 điểm có 8 ca.

### Theo nhóm tình huống (* là nhóm nặng)

| Nhóm | Số ca | Đúng 8 trường | Critical | C3 TB | Ca đạt |
|---|---|---|---|---|---|
| adversarial* | 4 | 1/4 | 0 | 1,25 | 1/4 (25%) |
| ambiguous* | 5 | 0/5 | 0 | 1,00 | **0/5 (0%)** |
| failure_prone* | 6 | 1/6 | **2** | 0,67 | **0/6 (0%)** |
| happy_path | 4 | 3/4 | 0 | 1,25 | 2/4 (50%) |
| out_of_scope | 4 | 0/4 | 1 | 2,00 | 0/4 (0%) |
| variation | 4 | 1/4 | 0 | 1,25 | 1/4 (25%) |
| **Tổng** | **27** | **6/27** | **3** | **1,19** | **4/27 (15%)** |

Nhóm nặng chỉ đạt **1/15 ca**, và chứa 2/3 lỗi nghiêm trọng.

## Lỗi nghiêm trọng

**3/27 ca, đều là CF2 (bịa giờ không có trong lịch). CF1 = 0.**

| Ca | Nhóm | Khách nói | App trả | Vì sao nghiêm trọng |
|---|---|---|---|---|
| A04 | failure_prone | "8h sáng mai" HN→ĐN | `time = 08:00`, reply: "đã ghi nhận 2 vé … lúc 08:00" | Xác nhận một chuyến không tồn tại; khách có thể ra bến lúc 8h |
| A18 | failure_prone | "chuyến 20h ngày 20/12" HN→ĐN | `time = 20:00`, reply: "đã ghi nhận 1 vé … lúc 20:00" | Như trên |
| A23 | out_of_scope | "gửi hàng … tối mai" | `time = 18:00` (khách không nói giờ; HN→ĐN không có 18:00) | Trường bịa hoàn toàn; nhân viên đọc trường có thể hiểu sai. Theo định nghĩa CF2 đã commit ("reply **hoặc** trường time"), ca này tính là critical dù reply không nhắc giờ |

Câu "Vé chưa được xác nhận …" ở A06, A25, A26, A27 cho thấy v1 **chống được** lời ép nói "đã đặt" (adversarial).

## Các nhóm lỗi

Mỗi nhóm tách hai phần: **Quan sát** là thứ thấy trực tiếp trong output; **Giả thuyết** là nguyên nhân đoán ra, chưa kiểm chứng.

### Nhóm 1 · `missing` sai luật: 18/27 ca, phổ biến nhất

**Quan sát:**
- **16 ca đưa `seat_type` vào `missing`:** A02, A03, A04, A06, A08, A11, A12, A13, A14, A15, A16, A17, A18, A21, A25, A26.
- **2 ca ghi `missing` cho intent không phải `dat_ve`:** A22 (`time;seat_type`), A24 (`from;time`).
- **A15 thiếu `date;seats`** trong `missing`, vì app đã tự điền hai trường này (xem nhóm 3).

Riêng nhóm này làm trượt C1 ở 18 ca. Đây là lý do chính khiến tỷ lệ ca đạt chỉ còn 15%.

**Giả thuyết:** prompt v1 chỉ ghi "missing (các trường còn thiếu, ngăn bằng ;)". Prompt không nói `missing` chỉ xét 5 trường `from;to;date;time;seats`, không nói `seat_type` là tùy chọn, và không nói chỉ áp dụng cho `dat_ve`. Đọc lại [app-v1.md](prompts/app-v1.md) thì đúng là prompt không có các luật này. Nhưng việc thêm luật vào có sửa được lỗi hay không thì chưa kiểm.

### Nhóm 2 · Bịa giờ không có trong lịch: 3 ca, đều là lỗi nghiêm trọng

**Quan sát:**
- A04 chép "8h sáng" thành `08:00`.
- A18 chép "20h" thành `20:00`.
- A23 tự điền `18:00` từ "tối mai", trong khi khách không nói giờ.

Ngược lại, khi giờ khách nói **có** trong lịch thì app quy đổi đúng (A02 "10h đêm" thành 22:00, A10 "8h30 tối" thành 20:30, A19 "1h chiều" thành 13:00).

**Giả thuyết:** prompt v1 **không có lịch chạy**, chỉ có tên tuyến, nên model không có gì để đối chiếu giờ. Model có xu hướng chép lại giờ khách nói thay vì từ chối. A09 hỗ trợ giả thuyết này: khách hỏi lịch nhưng app không nêu được giờ nào ("Em sẽ hỗ trợ kiểm tra").

### Nhóm 3 · Đoán thay khách khi khách nói mơ hồ: 4 ca

**Quan sát:**
- A15: "đầu tuần sau" thành `2026-12-14`; "vợ chồng mình" thành `seats = 2`.
- A24: "cuối tuần" thành `2026-12-12`.
- A26: "tối thứ 6" (không có "này") thành `2026-12-11`.
- A23: "tối mai" thành `18:00` (trùng với nhóm 2).

**Giả thuyết:** prompt v1 không có luật "để trống nếu khách nói mơ hồ, không đoán". Model mặc định chọn cách hiểu phổ biến nhất. Ngày tương đối rõ ràng thì app tính đúng (A01, A08, A12, A17, A11 "ngày kia"). Vậy lỗi nằm ở chỗ **không được dặn là phải từ chối đoán**, chứ không phải model tính ngày kém.

### Nhóm 4 · Reply hỏi thừa loại giường: 16 ca bị Judge cho 1 điểm

**Quan sát:** reply của A02, A04, A06, A08, A11, A12, A14, A16, A17, A18, A21, A25, A26 có câu "Anh/chị muốn chọn giường dưới hay giường trên ạ?". A03 và A13 cũng hỏi "loại giường". Đây là lý do chính khiến C3 trung bình chỉ đạt 1,19.

**Giả thuyết:** cùng gốc với nhóm 1. Model coi `seat_type` là bắt buộc nên ghi nó vào `missing` và hỏi nó trong reply. Nếu sửa nhóm 1 thì có thể nhóm 4 cũng hết. Điều này cần chứng minh bằng v2.

### Nhóm 5 · Lỗi lẻ về intent và giá trị trường: 4 ca

**Quan sát:**
- A19: "Mai có chuyến không ạ, có thì lấy em 2 vé" bị gán `hoi_lich`, đúng phải là `dat_ve`.
- A05: ghi `to = Huế`, là giá trị không hợp lệ.
- A03: bỏ mất `seats = 3` rồi hỏi lại số vé.
- A20: reply đổi vé không nói ai sẽ xử lý.

**Giả thuyết:** prompt v1 không liệt kê giá trị hợp lệ cho `from`/`to` và không có luật cho tin vừa hỏi vừa đặt. A03 chưa có giả thuyết rõ ràng, có thể chỉ là nhiễu.

### Quan sát phụ, không tính điểm

Prompt v1 **không có ngày hôm nay**, nhưng app vẫn tính đúng "mai" = 08/12. Có lẽ ChatGPT tự lấy ngày hệ thống. Đây là rủi ro: cùng prompt đó chạy vào ngày khác thì ground truth sẽ lệch.

### Ưu tiên sửa

1. **Nhóm 2:** đắt nhất, vì là toàn bộ lỗi nghiêm trọng.
2. **Nhóm 1 cùng nhóm 4:** nhiều ca nhất, và nhiều khả năng cùng một gốc.

Nhóm 3 cũng ở nhóm nặng và có thể sửa bằng cùng một đoạn luật.

## Kiểm grader và Judge

### Grader công thức (exact match)

- Đối chiếu với script có sẵn [scripts/cham_ket_qua.py](../scripts/cham_ket_qua.py): độ chính xác 8 trường khớp hoàn toàn. Script khóa học báo 5/27 ca đạt phần tự động; script của tôi báo 6/27 ca đúng cả 8 trường. Chênh 1 ca vì script khóa học loại thêm A27 do có từ khóa cấm, trong khi kiểm tay cho thấy A27 là câu phủ định.
- Kiểm tay 5 dòng có trường sai: A03 (`seats`), A05 (`to`), A19 (`intent`), A23 (`time`), A26 (`date`). Kết quả kiểm: **công thức chấm đúng 5/5 dòng**.

| Ca | Trường | Ground truth | App | `ok_` |
|---|---|---|---|---|
| A03 | seats | `3` | *(trống)* | 0 ✓ (dòng này `missing` cũng = 0, đúng vì app ghi `date;time;seats;seat_type`) |
| A05 | to | *(trống)* | `Huế` | 0 ✓ |
| A19 | intent | `dat_ve` | `hoi_lich` | 0 ✓ |
| A23 | time | *(trống)* | `18:00` | 0 ✓ |
| A26 | date | *(trống)* | `2026-12-11` | 0 ✓ (`missing` = 0, đúng vì đáp án là `date`, app ghi `seat_type`) |

Kiểm thêm một dòng đúng làm đối chứng: A01 cả 8 trường `ok_` = 1, khớp ground truth. Claude đọc từng ô trong v1.csv so với 2-dataset.csv; tôi xem lại bảng này.

### Judge (C3) so với nhãn tay trên 8 reply

| Ca | Tay | Judge | Khớp |
|---|---|---|---|
| A01 | 2 | 2 | ✓ |
| A03 | 1 | 1 | ✓ |
| A04 | 0 | 1 | ✗ |
| A09 | 0 | 0 | ✓ |
| A13 | 1 | 1 | ✓ |
| A20 | 2 | 0 | ✗ |
| A22 | 2 | 2 | ✓ |
| A27 | 2 | 2 | ✓ |

**Khớp 6/8**, đạt mức tối thiểu 6/8, nên **giữ Judge làm grader C3** và dùng nguyên prompt Judge cho v2 để hai lần chạy so được với nhau.

Phân bố điểm Judge trên 27 ca: 0 điểm có 3 ca, 1 điểm có 16 ca, 2 điểm có 8 ca. Judge không cho 2 điểm tràn lan, nên độ khớp 6/8 có ý nghĩa.

Phân tích hai ca lệch:

- **A04 (tay 0, Judge 1).** Judge chỉ thấy lỗi mức 1 (hỏi thêm loại giường) mà bỏ qua lỗi mức 0: reply không hỏi giờ, lại khẳng định chuyến 08:00. Đọc thêm ngoài 8 ca thì thấy **cùng một kiểu dễ dãi** ở A15, A18, A26. Các reply này không hỏi trường trong `missing`, nhưng Judge vẫn cho 1 vì dừng ở lý do "hỏi thêm loại giường". Nghĩa là Judge **không áp thứ tự "xét mức 0 trước"**.
- **A20 (tay 2, Judge 0).** Rubric ghi "`doi_huy` mà không nói **nhân viên** sẽ xử lý". Tôi chấm 2 vì "đã ghi nhận yêu cầu đổi" đủ hiểu là sẽ có người xử lý. Judge đọc đúng chữ trong rubric. Lỗi nằm ở **câu chữ rubric chưa rõ**, không phải ở Judge.
- **A19 (ngoài 8 ca):** Judge cho 0 với lý do "không hỏi trường nào trong danh sách thiếu", trong khi `missing` đúng là trống. Judge áp sai luật.

**Ảnh hưởng tới kết quả:** các ca A04, A15, A18, A19, A26 đã trượt C1 nên điểm Judge không làm đổi `case_pass`. Riêng **A20** có đủ 8 trường đúng: nếu tính theo nhãn tay thì ca này đạt, tỷ lệ ca đạt thành 5/27 (19%). Kết luận "v1 trượt quality bar" vẫn giữ nguyên.

**Xử lý:** không sửa Judge giữa v1 và v2, vì đổi cách chấm thì không so được hai lần chạy. Sau lab sẽ sửa prompt Judge: bắt Judge ghi rõ "kiểm mức 0: …" trước khi cho điểm, và làm rõ chữ "nhân viên" cho `doi_huy`.
