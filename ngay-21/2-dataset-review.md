# 2 · Nhật ký soát dataset

Tự giải từng ca trước khi xem ground truth. Ghi rõ ca đã sửa, lý do và kết quả soát chéo theo [Bước 2](../docs/04-dataset.md).

## Cách soát

- Dataset v1.0 có 27 ca: A01–A06 lấy từ đề, A07–A27 do AI (Claude Code) viết nháp theo luật trong [1-task.md](1-task.md).
- Ẩn cột đáp án (intent → missing), tự giải 8 trường cho từng ca, rồi mới so với ground truth.
- Kết quả tự giải: khớp <!-- Điền số ca khớp -->/27 ca.

## Ca đã sửa

| Mã ca | Ground truth AI đề xuất | Tôi sửa thành | Lý do theo đặc tả |
|---|---|---|---|
| A26 | `date = 2026-12-11`, `missing` trống | `date` trống, `missing = date` | Khách viết "tối thứ 6" **không có chữ "này"**, nên có thể là thứ Sáu tuần này (11/12) hoặc tuần sau (18/12). AI đã tự chọn tuần này, tức là đoán thay khách, trái luật "không đoán ngày khi khách nói mơ hồ". Đã thêm luật vào 1-task.md |
| A20 | `date = 2026-12-12` | Giữ nguyên | Kiểm lại theo luật mới: "thứ Bảy" không có "này" nhưng được neo vào "từ thứ Sáu **này**", nên rõ là 12/12 |

## Soát chéo 5 ca với bạn cùng bàn

<!-- Điền: tên/mã bạn soát chéo (không bắt buộc ghi tên thật), 5 mã ca đưa cho bạn (gợi ý A03, A13, A15, A20, A23), bạn giải ra gì, chỗ nào khác ground truth, và xử lý thế nào. -->

## Quyết định về ca NEEDS_REVIEW và thay đổi đặc tả

| Mã ca | Vấn đề | Quyết định | Lý do |
|---|---|---|---|
| A13 | "Cho mình đặt vé đi Sa Pa nhé": khách không nói điểm đi; chỉ có tuyến HN→SP nên có thể suy ra from = Hà Nội | **Giữ `from` trống**, `missing = from;date;time;seats` | Theo luật "chỉ trích điều khách nói rõ, không đoán thay khách" ở 1-task.md. Hỏi lại điểm đi tốn 1 câu, còn đoán sai thì nhân viên gọi nhầm tuyến |

Thay đổi đặc tả ở Bước 1: duyệt 6 giả định AI đề xuất trong `1-task.md` (giờ không ghi buổi, "chuyến tối", ngày `dd/mm` không năm, "vợ chồng", vừa hỏi vừa đặt, đổi vé lấy ngày mới). Giữ cả 6 và đánh dấu **[đã chốt]**.
