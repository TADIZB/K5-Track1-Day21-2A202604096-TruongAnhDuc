# Nhật ký hỗ trợ AI

Ghi rõ việc AI làm, bạn làm và bạn đã kiểm lại thế nào. Xem [hướng dẫn nộp bài](../docs/08-submission.md).

Có ba vai AI, mỗi vai một chat riêng:
- **Chat Trợ lý:** Claude Code (Claude Opus) trong VS Code, đọc được repo và đáp án.
- **Chat App:** ChatGPT-6. Mỗi phiên bản v1, v2 chạy trong một chat mới và chỉ nhận input, không nhận đáp án.
- **Chat Giám khảo:** chat riêng, chỉ nhận prompt [judge.md](prompts/judge.md) và dữ liệu cần chấm. Mỗi lần chấm (v1, v2) dùng một chat mới.

| Việc | AI làm gì? | Bạn làm gì? | Đã kiểm lại và sửa thế nào? |
|---|---|---|---|
| Đọc đề, lập kế hoạch | Claude đọc repo, tóm tắt 6 bước, rubric 100 điểm và các lỗi dễ mất điểm | Chọn bài A | Đối chiếu với RUBRIC.md và CHECKPOINTS.md |
| §1 Định nghĩa task | Claude viết nháp [1-task.md](1-task.md): bảng output, ràng buộc, 8 ca biên, và **6 giả định** cho chỗ đặc tả gốc còn hở | Duyệt từng giả định (giờ không ghi buổi, "chuyến tối", ngày không năm, "vợ chồng", vừa hỏi vừa đặt, đổi vé lấy ngày mới) và chốt giữ cả 6 | Đọc lại theo ví dụ Claude đưa cho từng giả định; đánh dấu **[đã chốt]** |
| §2 Sinh dataset | Claude viết 21 ca mới (A07–A27) cộng 6 ca mẫu, kèm ground truth và rationale; đánh dấu A13 là NEEDS_REVIEW | Đọc lại các ca theo luật 1-task.md (không ghi số ca khớp khi tự giải); quyết định A13 giữ `from` trống | Claude chỉ ra các ca đáng nghi (A26, A23, A24…). Tôi **sửa A26**: "tối thứ 6" không có "này" là mơ hồ nên `date` để trống. Thêm luật mới vào 1-task.md; kiểm lại A20 theo luật mới (giữ nguyên). Ghi ở [2-dataset-review.md](2-dataset-review.md) |
| §2 Soát chéo | — | **Chưa thực hiện** | Ghi rõ là chưa làm trong 2-dataset-review.md |
| §3 Vibe check | — | Chạy prompt v1 trên ChatGPT với 5 input (A03, A04, A06, A15, A22), chỉ gửi input | Claude đọc output cùng tôi và rút ra 5 kiểu lỗi kèm mã ca |
| §3 Rubric, quality bar, luật quyết định | Claude viết nháp 3 tiêu chí (thang 0–2, áp mức 0 trước), 2 loại lỗi nghiêm trọng (CF1, CF2), ngưỡng, luật Ship/Iterate/Revert, và bảng thử luật bằng 5 kết quả giả định | **Chốt giữ nguyên các ngưỡng**; ghi tên model | **Commit [3-rubric.md](3-rubric.md) trước khi có v1.csv** (commit `0a0a91c`) |
| §3 Prompt Judge | Claude viết [judge.md](prompts/judge.md): chỉ chấm reply, kèm lịch và thứ tự áp mức | — | Kiểm bằng 8 nhãn tay ở §4 |
| §4 Chạy v1 | Claude soạn sẵn 3 lô input và câu hướng dẫn CSV | Chạy ChatGPT-6 (chat mới, prompt v1 nguyên văn, không đưa đáp án) | Không sửa hay Regenerate output |
| §4 Chấm trường | Claude viết [scripts/cham_lab.py](../scripts/cham_lab.py) (exact match, gắn cờ CF1 bằng regex, gắn cờ CF2 theo lịch) và [tao_phieu_cham.py](../scripts/tao_phieu_cham.py) (phiếu chấm tay) | Xem lại bảng kiểm 5 dòng công thức (A03, A05, A19, A23, A26) do Claude đọc từng ô | Claude kiểm 5/5 dòng chấm đúng, cộng 1 dòng đối chứng A01. Đối chiếu với `scripts/cham_ket_qua.py` của khóa học: độ chính xác 8 trường khớp hoàn toàn |
| §4 Nhãn lỗi nghiêm trọng v1 | Claude gắn cờ tự động và gợi ý nhãn kèm lý do | Chấm cả 27 ca trên [v1-phieu-cham.md](../ket-qua/v1-phieu-cham.md) | Claude chỉ ra 3 chỗ tôi chấm lệch rubric đã commit. Tôi sửa **A23 thành 1** (đúng định nghĩa CF2 "reply hoặc trường time") và **A13 thành 1** (hỏi thừa loại giường, cho nhất quán với A03), điền A05 = 0, và **giữ A20/A27 = 2** kèm lý do |
| §4 Kiểm Judge | — | Chấm tay 8 reply **trước khi** xem Judge | Khớp **6/8**. Hai ca lệch: A04 (Judge bỏ qua lỗi mức 0) và A20 (câu chữ "nhân viên" trong rubric chưa rõ). Phân tích ở [4-analysis.md](4-analysis.md) |
| §4 Phân tích lỗi | Claude viết 4-analysis.md: bảng theo trường, theo nhóm, theo tiêu chí; 5 nhóm lỗi kèm mã ca, tách quan sát với giả thuyết | Đọc lại các giả thuyết | Đối chiếu từng giả thuyết với nguyên văn prompt v1 (ví dụ: prompt v1 thật sự không có lịch chạy) |
| §5 Prompt v2 | Claude đề xuất sửa nhóm 1, 2, 4 | **Quyết định gộp thêm nhóm 3**; không sửa nhóm 5 | Mỗi thay đổi gắn với nhóm lỗi và mã ca ở đầu [app-v2.md](prompts/app-v2.md). Claude cảnh báo rủi ro "dạy theo đề" vì ví dụ trong prompt trùng input A15, A26 |
| §5 Chạy và chấm v2 | Claude chấm bằng đúng script v1; gợi ý nhãn critical v2 (cả 27 ca = 0) | Chạy v2 trên chat mới, cùng model; chạy Judge v2 bằng cùng prompt Judge; đọc lại A20, A27 rồi xác nhận nhãn critical | Claude phát hiện 10 reply trống và các ca thụt lùi. Dòng A06 thừa cột đã được làm sạch và ghi lại |
| §5 Quyết định | Claude áp luật đã commit theo thứ tự Ship → Iterate → Revert | **Quyết định: Iterate** | So với luật trong 3-rubric.md: chưa qua ngưỡng; +22 điểm % ≥ 10; critical giảm 3 → 0 |
| §5 Dataset v1.1 | Claude đề xuất 4 ca mới (A28–A31) từ lỗi mới của v2 | Đồng ý thêm 4 ca | Chạy `kiem_dataset.py` (31 ca, 6 nhóm); không đưa vào bảng so v1–v2 |
| README, AI log | Claude viết nháp 3 dòng trả lời sếp và log này | Đọc lại, sửa nếu sai | — |
