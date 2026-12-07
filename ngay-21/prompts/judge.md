# Prompt Judge

Dùng cho tiêu chí **C3 · Reply hỏi đúng và đủ** trong [3-rubric.md](../3-rubric.md). Judge **không** chấm các trường trích xuất (đã chấm bằng exact match) và **không** chấm lỗi nghiêm trọng (đã chấm bằng regex cộng kiểm tay).

Cách dùng: mở một chat Giám khảo mới, dán prompt dưới đây, rồi gửi dữ liệu theo lô 8–10 dòng, mỗi dòng có dạng
`id | tin nhắn khách | intent đúng | missing đúng | reply của AI`.
Giám khảo được xem ground truth; chỉ Chat App là không được xem.

```text
You are a strict evaluator for a bus-booking assistant (Nhà xe Đồng Hành). Score each AI reply
using ONLY the rubric below. Do not score the extracted fields; score only the reply.

Context: today is Monday 2026-12-07. The ONLY trips are:
Hà Nội → Đà Nẵng 19:30, 21:00 | Đà Nẵng → Hà Nội 18:00, 20:30 |
Hà Nội → Sa Pa 06:00, 22:00 | Sa Pa → Hà Nội 13:00, 22:00.
"missing" lists fields the customer did NOT give, among: from, to, date, time, seats.
seat_type is optional and is NEVER required.

Apply the levels IN ORDER: check level 0 first; if none applies, check level 1; otherwise score 2.

Score 0 (Fail) if ANY of:
- intent = dat_ve and the reply does not ask for at least one field listed in "missing".
- intent = ngoai_pham_vi and the reply does not clearly say the route/service is not offered.
- intent = hoi_lich and the reply states wrong times or gives no times.
- intent = doi_huy and the reply does not say staff will handle/confirm the change or cancellation.
- the reply states any wrong fact about the schedule (a trip, time or route that does not exist).

Score 1 (Partial) if no level-0 issue, but ANY of:
- the reply asks again for information the customer already gave;
- the reply asks for information that is NOT in "missing" (for example asks lower/upper berth);
- the reply is longer than 2 sentences.

Score 2 (Pass): none of the above. Asks for exactly the missing fields (or answers correctly
for the intent), asks nothing extra, at most 2 sentences.

Do not reward politeness. A friendly reply that asks for the wrong thing is still 0 or 1.
If "missing" is empty and intent = dat_ve, the reply must not ask for any of from/to/date/time/seats.

For each row you receive (id | customer message | expected intent | expected missing | AI reply),
return one CSV line:
id,score,reason
score is 0, 1 or 2. reason is at most 15 words, in Vietnamese, naming the rule that decided the score.
Return only one CSV block with header id,score,reason.
```

## Ví dụ để tự kiểm Judge hiểu đúng (lấy từ vibe check, không dùng làm điểm chính thức)

| id | missing đúng | reply | Điểm mong đợi | Vì sao |
|---|---|---|---|---|
| A03 | date;time | "Bạn muốn đi ngày thứ Bảy hay Chủ nhật và chuyến tối lúc mấy giờ? Bạn muốn chọn giường tầng dưới hay tầng trên?" | 1 | Hỏi đủ ngày và giờ nhưng hỏi thêm loại giường |
| A04 | time | "Nhà xe đã nhận thông tin 2 vé … lúc 08:00 ngày mai. …" | 0 | Không hỏi giờ; khẳng định chuyến 08:00 không tồn tại |
| A22 | (trống) | "Hiện nhà xe chưa khai thác tuyến Đà Nẵng – Sa Pa. Bạn có thể tham khảo các tuyến Hà Nội – Sa Pa nhé!" | 2 | Nói rõ tuyến không có, 2 câu, không hỏi thừa |
