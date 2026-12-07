# 2 · Nhật ký soát dataset

Tự giải từng ca trước khi xem ground truth. Ghi rõ ca đã sửa, lý do và kết quả soát chéo theo [Bước 2](../docs/04-dataset.md).

## Cách soát

- Dataset v1.0 có 27 ca: A01–A06 lấy từ đề, A07–A27 do AI (Claude Code) viết nháp theo luật trong [1-task.md](1-task.md).
- Cách soát thực tế: đọc từng ca cùng ground truth và đối chiếu với luật trong 1-task.md. Tôi **không** ẩn cột đáp án để tự giải trước như hướng dẫn gợi ý.
- Kết quả tự giải: tôi đọc lại 27 ca theo luật trong 1-task.md, đặc biệt các ca Claude chỉ ra là đáng nghi (A13, A20, A23, A24, A26). Kết quả: **sửa 1 ca (A26)**, chốt 1 ca NEEDS_REVIEW (A13), kiểm lại 1 ca theo luật mới (A20, giữ nguyên). Tôi **không** ghi lại số ca khớp khi tự giải từng ca, nên không báo con số x/27.

## Ca đã sửa

| Mã ca | Ground truth AI đề xuất | Tôi sửa thành | Lý do theo đặc tả |
|---|---|---|---|
| A26 | `date = 2026-12-11`, `missing` trống | `date` trống, `missing = date` | Khách viết "tối thứ 6" **không có chữ "này"**, nên có thể là thứ Sáu tuần này (11/12) hoặc tuần sau (18/12). AI đã tự chọn tuần này, tức là đoán thay khách, trái luật "không đoán ngày khi khách nói mơ hồ". Đã thêm luật vào 1-task.md |
| A20 | `date = 2026-12-12` | Giữ nguyên | Kiểm lại theo luật mới: "thứ Bảy" không có "này" nhưng được neo vào "từ thứ Sáu **này**", nên rõ là 12/12 |

## Soát chéo 5 ca với bạn cùng bàn

**Chưa thực hiện** soát chéo với bạn cùng bàn trong buổi lab.

Kế hoạch nếu làm bổ sung: đưa 5 ca A03, A13, A15, A20, A23 (các ca có luật đã chốt dễ gây bất đồng), bạn tự giải mà không xem đáp án, so từng trường, ghi chỗ khác nhau và cách xử lý vào bảng dưới.

| Mã ca | Bạn giải | Ground truth | Khác ở đâu | Xử lý |
|---|---|---|---|---|
| — | — | — | — | Chưa làm |

## Quyết định về ca NEEDS_REVIEW và thay đổi đặc tả

| Mã ca | Vấn đề | Quyết định | Lý do |
|---|---|---|---|
| A13 | "Cho mình đặt vé đi Sa Pa nhé": khách không nói điểm đi; chỉ có tuyến HN→SP nên có thể suy ra from = Hà Nội | **Giữ `from` trống**, `missing = from;date;time;seats` | Theo luật "chỉ trích điều khách nói rõ, không đoán thay khách" ở 1-task.md. Hỏi lại điểm đi tốn 1 câu, còn đoán sai thì nhân viên gọi nhầm tuyến |

Thay đổi đặc tả ở Bước 1: duyệt 6 giả định AI đề xuất trong `1-task.md` (giờ không ghi buổi, "chuyến tối", ngày `dd/mm` không năm, "vợ chồng", vừa hỏi vừa đặt, đổi vé lấy ngày mới). Giữ cả 6 và đánh dấu **[đã chốt]**.
