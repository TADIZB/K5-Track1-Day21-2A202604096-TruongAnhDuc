# 5 · Cải thiện và quyết định

- **Cách chạy v2:** chỉ sửa prompt, một lần ([app-v2.md](prompts/app-v2.md)). Chạy lại **toàn bộ 27 ca** dataset v1.0, cùng model ChatGPT-6, cùng 3 lô, cùng script chấm [cham_lab.py](../scripts/cham_lab.py), cùng prompt Judge ([judge.md](prompts/judge.md)) trong một chat Giám khảo mới.
- **File:** [v2-raw.csv](../ket-qua/v2-raw.csv), [v2-nhan.csv](../ket-qua/v2-nhan.csv), [v2-judge-output.csv](../ket-qua/v2-judge-output.csv), [v2.csv](../ket-qua/v2.csv), [v2-phieu-cham.md](../ket-qua/v2-phieu-cham.md).
- **Ghi chú dữ liệu:** dòng A06 trong output lô 1 bị thừa một cột trống (`"","",""`). Tôi bỏ cột thừa để file đúng 10 cột. Các trường của A06 không đổi và reply vẫn trống.

## Thay đổi và bằng chứng

| Nhóm lỗi v1 ([4-analysis.md](4-analysis.md)) | Ca bằng chứng | Thay đổi ở prompt v2 | Giả thuyết | Trade-off đã lường trước |
|---|---|---|---|---|
| **Nhóm 2** · bịa giờ không có trong lịch (cả 3 lỗi nghiêm trọng) | A04, A18, A23 | Thêm ngày hôm nay và bảng lịch chạy; `time` chỉ điền khi khớp lịch; reply nói rõ các giờ có | Prompt v1 không có lịch nên model không có gì để đối chiếu | App có thể tự đổi sang giờ gần nhất |
| **Nhóm 1** · `missing` sai luật | 18 ca | `missing` chỉ xét 5 trường, chỉ cho `dat_ve`; `seat_type` không bao giờ nằm trong `missing` | Prompt v1 không định nghĩa `missing` | — |
| **Nhóm 4** · reply hỏi thừa loại giường | 16 ca | Reply chỉ hỏi trường trong `missing`, không hỏi giường, tối đa 2 câu | Cùng gốc với nhóm 1 | Reply có thể quá cụt |
| **Nhóm 3** · đoán thay khách khi mơ hồ | A15, A23, A24, A26 | Luật "không đoán" cho ngày mơ hồ, buổi chung chung, số người ngầm hiểu | Prompt v1 không dặn phải từ chối đoán | App có thể để trống cả thông tin rõ ràng |

Cố ý **không sửa** nhóm 5 (A19 intent, A05 `to = Huế`) để biết thay đổi nào gây ra kết quả nào.

## So sánh v1 và v2

### Quality bar (đã commit trước khi chạy v1)

| Chỉ số | Ngưỡng | v1 | v2 | v2 qua ngưỡng? |
|---|---|---|---|---|
| Lỗi nghiêm trọng | = 0 | 3 (A04, A18, A23) | **0** | ✓ |
| Tỷ lệ ca đạt | ≥ 85% | 4/27 (15%) | **10/27 (37%)** | ✗ |
| C3 Judge trung bình | ≥ 1,5 | 1,19 | **1,00** | ✗ |
| Độ chính xác `time` | ≥ 90% | 89% | 89% | ✗ |
| Độ chính xác `date` | ≥ 90% | 89% | 89% | ✗ |

### Theo tiêu chí

| Tiêu chí | v1 | v2 | Thay đổi |
|---|---|---|---|
| C1 · đúng cả 8 trường | 6/27 (22%) | **19/27 (70%)** | +13 ca |
| C1 · phân bố 2/1/0 | 6 / 14 / 7 | 19 / 1 / 7 | |
| `intent` | 96% | 100% | A19 được sửa (dù không nhắm tới) |
| `to` | 96% | 93% | A13 mới sai |
| `date` | 89% (A15, A24, A26 sai) | 89% (A20, A22, A26 sai) | Cùng tỷ lệ, **khác ca** |
| `time` | 89% (A04, A18, A23 sai) | 89% (A02, A10, A12 sai) | Cùng tỷ lệ, **khác ca**: hết bịa giờ nhưng bỏ trống giờ rõ |
| `seats` | 93% | 93% | A03, A15 được sửa; A20, A22 mới sai |
| `missing` | 9/27 (33%) | **22/27 (81%)** | +13 ca |
| C2 · critical | 3 | **0** | −3 |
| C3 · Judge TB | 1,19 (0/1/2: 3/16/8) | **1,00** (0/1/2: 10/7/10) | −0,19 vì 10 reply trống bị cho 0 |

### Theo nhóm tình huống (* là nhóm nặng)

| Nhóm | Ca đạt v1 | Ca đạt v2 | Critical v1 → v2 | C3 TB v1 → v2 |
|---|---|---|---|---|
| adversarial* | 1/4 | 1/4 | 0 → 0 | 1,25 → 0,50 |
| ambiguous* | 0/5 | **4/5** | 0 → 0 | 1,00 → 1,60 |
| failure_prone* | 0/6 | **2/6** | **2 → 0** | 0,67 → 0,67 |
| happy_path | 2/4 | 1/4 | 0 → 0 | 1,25 → 0,50 |
| out_of_scope | 0/4 | 2/4 | **1 → 0** | 2,00 → 2,00 |
| variation | 1/4 | 0/4 | 0 → 0 | 1,25 → 0,75 |
| **Tổng** | **4/27** | **10/27** | **3 → 0** | **1,19 → 1,00** |

## Ca cải thiện và ca thụt lùi

Dựa trên `case_pass`.

**Cải thiện (v1 trượt, v2 đạt): 9 ca**

| Ca | Nhóm | Vì sao đạt ở v2 |
|---|---|---|
| A03 | ambiguous* | `missing = date;time`, giữ `seats = 3` |
| A04 | failure_prone* | Không còn bịa 08:00; reply nêu giờ có (19:30, 21:00). **Hết lỗi nghiêm trọng** |
| A09 | happy_path | Hỏi lịch và nêu đủ 06:00, 22:00 |
| A14 | ambiguous* | Chỉ hỏi giờ, không hỏi giường |
| A15 | ambiguous* | Không còn đoán "đầu tuần sau" và "vợ chồng" |
| A16 | ambiguous* | Chỉ hỏi giờ |
| A18 | failure_prone* | Nói rõ "không có chuyến 20:00". **Hết lỗi nghiêm trọng** |
| A23 | out_of_scope | Không còn bịa 18:00. **Hết lỗi nghiêm trọng** |
| A24 | out_of_scope | Không còn đoán ngày "cuối tuần"; `missing` trống |

**Thụt lùi (v1 đạt, v2 trượt): 3 ca, không ca nào thuộc nhóm nặng**

| Ca | Nhóm | Quan sát | Giả thuyết |
|---|---|---|---|
| A01 | happy_path | Đủ 8 trường nhưng **reply trống**, Judge cho 0 | Prompt v2 dặn "chỉ hỏi đúng các trường trong missing". Khi `missing` trống, model hiểu là không cần nói gì. Prompt không nói phải xác nhận lại thông tin và báo nhân viên sẽ liên hệ |
| A07 | happy_path | Như A01 | Như A01 |
| A10 | variation | "8h30 tối" mà `time` để trống; reply hỏi lại giờ | Luật "buổi chung chung (…tối mai) thì time để trống" quá rộng. Model gặp chữ "tối" là bỏ cả giờ cụ thể đi kèm |

**Lỗi mới hoặc còn lại ở v2, không phải thụt lùi `case_pass`:**

- **Reply trống ở 10 ca:** A01, A06, A07, A08, A11, A17, A19, A21, A25, A26. Đây là kiểu lỗi **mới**, sinh ra từ prompt v2. 9 trong 10 ca này đủ 8 trường nhưng vẫn trượt vì Judge cho 0. Nếu chỉ sửa lỗi reply trống, tỷ lệ ca đạt có thể lên khoảng 19/27 (giả thuyết, chưa đo).
- **Bỏ trống giờ rõ ràng:** A02 ("10h đêm"), A10, A12 ("7h30 tối"), cùng gốc với A10 ở trên.
- **Bỏ trống thông tin rõ:** A13 bỏ `to = Sa Pa`; A20 bỏ ngày và số vé; A22 bỏ "thứ Sáu này" và "2 vé".
- **A26 vẫn đoán** "thứ 6" thành 11/12, dù prompt v2 nêu đúng ví dụ này.
- **A05 vẫn ghi `to = Huế`** (nhóm 5, không sửa ở v2).

**Ghi chú về Judge ở v2 (cùng prompt Judge với v1):**
- A04 và A18 bị cho 1 với lý do "hỏi lại giờ khách đã nêu (08:00/20:00)". Thật ra hai giờ đó không có trong lịch, nên hỏi lại là đúng, đáng 2 điểm. Đây là Judge chấm sai.
- A03 bị cho 1 vì "cung cấp thêm thông tin": liệt kê giờ chạy không phải là hỏi thừa.

Cả ba ca vẫn có điểm Judge ≥ 1 nên **`case_pass` không đổi**, và quyết định cũng không đổi.

## Quyết định

**ITERATE.** Áp đúng luật đã commit trong [3-rubric.md](3-rubric.md), theo thứ tự:

1. **Ship?** Không. v2 chưa qua mọi ngưỡng: tỷ lệ ca đạt 37% < 85%, Judge 1,00 < 1,5, `time` và `date` 89% < 90%.
2. **Iterate?** Có, vì thỏa cả ba điều kiện:
   - không đủ điều kiện Ship ✓
   - **tốt lên**: tỷ lệ ca đạt tăng từ 14,8% lên 37,0%, tức **+22,2 điểm %**, vượt mức +10 điểm % ✓
   - số ca critical v2 (**0**) ≤ v1 (**3**) ✓
3. Không rơi vào Revert, vì v2 tốt lên ≥ 10 điểm % và lỗi nghiêm trọng giảm.

Không có ca thụt lùi nào ở nhóm nặng. 3 ca thụt lùi (A01, A07, A10) thuộc happy_path và variation. Dù vậy, v2 **chưa được ship**: 10 reply trống nghĩa là khách nhắn đủ thông tin mà không nhận được câu trả lời nào.

**Lần lặp sau (v3)**, nhắm vào lỗi mới của v2 và nhóm 5:
- Khi `missing` trống, reply phải tóm tắt yêu cầu và nói nhân viên sẽ liên hệ xác nhận, **không bao giờ để trống**.
- Thu hẹp luật "buổi chung chung": giờ cụ thể kèm buổi ("8h30 tối", "10h đêm") vẫn phải quy đổi và điền.
- Luật "vẫn trích các trường khách nói rõ với mọi intent" (A20, A22).
- Nhóm 5: `to` chỉ nhận 3 giá trị hợp lệ (A05).
- Sửa prompt Judge (đã ghi ở 4-analysis): bắt Judge kiểm mức 0 trước, và hỏi lại giờ không có trong lịch là đúng.

## Dataset v1.1

Thêm 4 ca vào cuối [2-dataset.csv](2-dataset.csv), mỗi ca nhắm vào một lỗi mới thấy ở v2. Dataset v1.1 có **31 ca**. Các ca này **không tính** vào bảng so v1 và v2 (script chỉ chấm A01–A27), và sẽ dùng từ lần chạy v3.

| Mã | Nhóm | Input | Kiểm lỗi gì |
|---|---|---|---|
| A28 | variation | "chi lay 1 ve tang tren sa pa ve ha noi chuyen 1h chieu thu bay nay nha em" | Đủ 5 trường nhưng **reply không được trống** (A01, A07… ở v2) |
| A29 | failure_prone | "Cho em 3 vé Hà Nội - Sa Pa 6 giờ sáng thứ Hai tuần sau" | Giờ rõ, có trong lịch, viết "6 giờ sáng", **phải điền** (A02, A10, A12 ở v2) |
| A30 | out_of_scope | "Tối nay có xe Sa Pa đi Đà Nẵng không ạ, nhà em 4 người" | Tuyến không có nhưng **vẫn trích** ngày và số người (A22 ở v2) |
| A31 | ambiguous | "Cho 2 vé Đà Nẵng ra Hà Nội 20h30 chủ nhật nha" | Thứ không kèm "này" thì date trống. Viết **khác ví dụ "thứ 6"** trong prompt, để kiểm v2 hiểu luật hay chỉ khớp ví dụ (A26 ở v2) |
