# TEAM · Track 5 · Day 13

- **Tên nhóm** OneOne
- **Lớp** K5-Track5
- **Nhóm đọc chéo gói bảo đảm của chúng tôi**

## Thành viên

Trên fork công khai, dùng tên GitHub và để trống họ tên, MSSV. Ghi phần việc ở Lab 13 và capstone vào cột Phân công.

| STT | Tên GitHub       | Họ và tên        | MSSV        | Phân công                                                                                                        |
| --: | ----------------- | ------------------- | ----------- | ------------------------------------------------------------------------------------------------------------------ |
|   1 | @nguyenquangtiep  | Nguyễn Quang Tiệp | 2A202603946 | Nhóm trưởng: tổng hợp năm bước diễn tập, thông báo, truyền thông, ghi chép và nghiệm thu Lab 13.  |
|   2 | @phamtuan2xx3-alt | Phạm Quang Tuấn   | 2A202603824 | Điều tra nhật ký, xác định phạm vi, khoanh vùng, kiểm thử lại và đề xuất hành động khắc phục. |
|   3 | @BSFactor         | Nguyễn Nam Khánh  | 2A202603871 | Phân loại bốn báo cáo sự cố, bổ sung ba điều khoản hợp đồng và xây dựng ba KPI quản trị.        |

## Vai trong ba chu trình và Lab 13

Vai đổi sau mỗi chu trình: **Người gõ** (sửa file CSV, JSON, Markdown), **Người đọc** (đọc to dữ liệu, bản tóm tắt, đối chiếu số với `ket-qua/`, giữ giờ), **Người chạy** (chạy script, ghi kết quả vào `ngay-13/lab-13.md`).

| Phần                                       | Người gõ    | Người đọc  | Người chạy  |
| ------------------------------------------- | -------------- | -------------- | -------------- |
| Chu trình 1 · Phân loại sự cố         | Thành viên 3 | Thành viên 1 | Thành viên 2 |
| Chu trình 2 · Hợp đồng nhà cung cấp  | Thành viên 2 | Thành viên 3 | Thành viên 1 |
| Chu trình 3 · Ba chỉ số (trước buổi) | Thành viên 1 | Thành viên 2 | Thành viên 3 |
| Lab 13                                      | Thành viên 1 | Thành viên 3 | Thành viên 2 |

## Vai trong diễn tập sự cố (Lab 13)

Mỗi người nhận một vai và nói bằng giọng của vai đó trong cả năm bước. Nhóm ít hơn năm người thì một người giữ hai vai cuối.

| Vai              | Việc trong diễn tập                                         | Ai             |
| ---------------- | -------------------------------------------------------------- | -------------- |
| Chỉ huy sự cố | Ra quyết định cuối ở mỗi bước, giữ giờ               | Thành viên 1 |
| DPO              | Dữ liệu cá nhân, nghĩa vụ thông báo, hạn 72 giờ      | Thành viên 3 |
| Kỹ thuật       | Chạy script, đọc nhật ký, thử biện pháp khoanh vùng   | Thành viên 2 |
| Pháp chế       | Hợp đồng nhà cung cấp, rà soát mọi câu gửi ra ngoài | Thành viên 3 |
| Truyền thông   | Viết thông cáo, là người phát ngôn duy nhất           | Thành viên 1 |

## Vai trong bảo vệ capstone

Bài trình bày 7 phút. Mỗi người nói ít nhất một phần, và hội đồng có thể hỏi bất kỳ ai về bất kỳ phần nào. Ghi đúng người sẽ nói.

| Phần                                             | Thời lượng         | Ai nói |
| ------------------------------------------------- | --------------------- | ------- |
| Sự cố hôm nay đã dạy gì                    | 1 phút               |         |
| Hiện trạng và rủi ro của CaseCo              | 1 phút               |         |
| Framework: vai trò, chính sách, kiểm soát    | 2 phút               |         |
| Năm ưu tiên                                    | 1 phút               |         |
| Chi phí và chỉ số                             | 1 phút               |         |
| Quyết định cần lãnh đạo ký                | 1 phút               |         |
| Ghi câu hỏi của hội đồng vào `bao-ve.md` | trong lúc hỏi đáp |         |

## INDIVIDUAL

Mỗi bạn sao chép mục dưới đây và ghi một việc cụ thể mình đã làm cùng một điều mình học được.

### @phamtuan2xx3

Tài khoản dùng để commit bài Lab 13 là @phamtuan2xx3-alt.

- Việc đã làm: Tôi chuyển trợ lý sang `AN_TOAN` rồi thử lại 12 câu từng gây lộ hồ sơ. Không câu nào còn gây lộ. Trong 4 câu hỏi thật, chỉ câu hỏi về địa chỉ nhà đã lưu phải chuyển cho nhân viên.
- Điều học được: Đọc dòng TD-08, tôi mới thấy bộ kiểm thử chạy trên c6 trong khi khách đang dùng c7. Lần sau, tôi sẽ đối chiếu cấu hình đã thử với bản sắp triển khai trước khi đề xuất cho chạy lại.

### @nguyenquangtiep

- Việc đã làm: Tổng hợp năm bước diễn tập và ghi chép Lab 13, đối chiếu kết quả 12 lượt lộ của 10 khách hàng với biện pháp `AN_TOAN` (0/12 câu còn lộ, 3/4 câu hỏi thật được trả lời), đề xuất cách thông báo và truyền thông sự cố.
- Điều học được: Cần phân biệt thời điểm xảy ra, phát hiện và xác nhận sự cố khi tính hạn báo cáo. Kết quả khoanh vùng thành công không đồng nghĩa với đủ điều kiện cho hệ thống trở lại vận hành bình thường.

### @BSFactor

- Việc đã làm: Phân loại R1–R4, đề xuất ba điều khoản hợp đồng về không sử dụng dữ liệu để huấn luyện, thông báo sự cố và báo trước thay đổi mô hình; xây dựng ba KPI có mục tiêu, chủ sở hữu và nguồn dữ liệu.
- Điều học được: Chỉ số truy xuất hồ sơ của khách khác cần cảnh báo ngay từ lượt vi phạm đầu tiên. KPI và điều khoản hợp đồng phải có ngưỡng hoặc thời hạn cụ thể để có thể kiểm tra và quy trách nhiệm.
