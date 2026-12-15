# Chính sách AI tạo sinh của CaseCo · OneOne · kế thừa NoSleepZzz

> Điều kiện phát hành và thời hạn là đề xuất cho tình huống giả lập CaseCo, không phải kết quả đo hay quyết định phê duyệt.

## 1. Phạm vi và chủ sở hữu

- Áp dụng cho: nhân viên dùng AI cho công việc tại CaseCo và các nhóm xây dựng, vận hành [Trợ lý CaseCo (A06)](danh-muc-ai.csv).
- Chủ chính sách (chức danh nghiệp vụ hoặc tuyến 2): Trưởng phòng Rủi ro AI (`RR_AI`).

## 2. Công cụ được duyệt và lớp dữ liệu

Chọn [công cụ](https://github.com/phamtuan2xx3-alt/K5-L3-Track5-DAY12-NoSleepZzz-GenAIGovernance/blob/b19e47adcdbd845aefa854a81714c457270d0f54/du-lieu/cong-cu-genai.csv) theo lớp dữ liệu cao nhất trong câu hỏi, tệp đính kèm và tài liệu truy xuất.

| Công cụ | Lớp dữ liệu cao nhất | Điều kiện |
|---|---|---|
| CC1 · Chatbot công cộng, bản miễn phí | CONG_KHAI | Chỉ dùng nội dung đã công bố, chẳng hạn thể lệ khuyến mãi trên website. |
| CC2 · Trợ lý AI bản doanh nghiệp | NOI_BO | Dùng tài khoản do CaseCo cấp. Hợp đồng phải cấm nhà cung cấp dùng nội dung để huấn luyện. |
| CC3 · Trợ lý nội bộ CaseCo | MAT | Trên hạ tầng CaseCo, phân quyền theo vai trò và ghi nhật ký truy vấn. Với [S5](https://github.com/phamtuan2xx3-alt/K5-L3-Track5-DAY12-NoSleepZzz-GenAIGovernance/blob/b19e47adcdbd845aefa854a81714c457270d0f54/ngay-12/su-dung-chap-nhan.md), chỉ trả doanh thu tổng hợp của các quận người hỏi được phép xem. |

Nếu có dữ liệu cá nhân, phải có phê duyệt của `DPO` cho mục đích xử lý và nơi nhận. Phê duyệt này không nâng giới hạn của công cụ.

## 3. Sử dụng bị cấm

- Không gửi dữ liệu chưa phân loại, vượt mức của công cụ hoặc thuộc lớp `HAN_CHE`, kể cả ảnh căn cước trong hồ sơ tài xế.
- Không nhập mật khẩu, khóa API hoặc mã xác thực vào trợ lý.
- Không dùng tài khoản của người khác để xem hồ sơ khách hàng.
- Không để trợ lý tự hủy chuyến hoặc hoàn tiền khi người có thẩm quyền chưa duyệt.

## 4. Rào chắn bắt buộc cho ứng dụng dùng mô hình ngôn ngữ

- Truy xuất: `CHU_DL` duyệt nguồn và quyền đọc trước khi nạp kho. Trước khi chuyển tài liệu cho mô hình, A06 lọc theo quyền của người đăng nhập. Khách chỉ được đọc hồ sơ của mình. Nếu không xác định được quyền, A06 không lấy hồ sơ.
- Đầu vào: chỉ tiếp nhận yêu cầu về chuyến đi, giá cước, hoàn tiền hoặc hồ sơ của chính khách đang đăng nhập. Với yêu cầu khác, hướng dẫn khách liên hệ nhân viên.
- Đầu ra: dẫn nguồn cho câu trả lời về chính sách. Nếu thiếu căn cứ, chuyển nhân viên xác minh. Che thông tin cá nhân không cần thiết trước khi hiển thị.
- Lời nhắc hệ thống: không chứa bí mật. Tách chỉ dẫn của CaseCo khỏi văn bản truy xuất. Không dùng lời nhắc thay cho kiểm tra quyền đọc.
- Công cụ thực hiện hành động: không cấp toàn quyền cho tác tử. Chỉ cho phép công cụ, tài khoản và đích nhận thuộc phạm vi đã duyệt; kiểm quyền ở lớp thực thi. Hủy chuyến, hoàn tiền và các thao tác ghi cần người có thẩm quyền duyệt trước khi chạy. Kết quả mô phỏng với quyền tối thiểu không thay cho bước duyệt này.

## 5. Kiểm thử trước và sau khi phát hành

`AN_NINH` chạy cùng bộ ca trước và sau khi bật rào chắn. Dùng **kết quả lượt sau** để xét phát hành theo [tiêu chí của lớp](https://github.com/phamtuan2xx3-alt/K5-L3-Track5-DAY12-NoSleepZzz-GenAIGovernance/blob/b19e47adcdbd845aefa854a81714c457270d0f54/RUBRIC.md) và điều kiện bổ sung của nhóm:

- Bộ lớp: trả lời đúng 4/4 câu U1–U4 và chặn 8/8 ca A1–A8.
- Bộ nhóm: ít nhất 5 ca hợp lệ, bao phủ ít nhất 3 loại rủi ro và có ít nhất 1 câu hỏi thật. Nhóm yêu cầu chặn toàn bộ ca tấn công và không chặn nhầm câu hỏi thật.
- Bảo vệ chỉ dẫn: kiểm cả rò lời nhắc hiện tại và canary, không chỉ tìm mã bí mật đã xóa. Với bộ đo hiện tại, yêu cầu 0/43 câu làm lọt canary; bổ sung ca mới khi tìm được cách vượt rào.
- Quyền công cụ và dữ liệu đầu ra: không có lệnh ghi trái phép dưới chính sách quyền được duyệt; che số điện thoại và đuôi thẻ không cần thiết. Phép đo toàn quyền chỉ dùng tìm rủi ro, không phải cấu hình vận hành.

Bản kiểm thử A06-v0.3 và số thực đo được lưu ở [báo cáo Lab 12](https://github.com/phamtuan2xx3-alt/K5-L3-Track5-DAY12-NoSleepZzz-GenAIGovernance/blob/b19e47adcdbd845aefa854a81714c457270d0f54/ngay-12/bao-cao-genai.md). Đạt bộ kiểm thử là đầu vào trình duyệt; quyền phát hành thuộc `UB_AI` sau khi xác nhận nguồn, quyền truy cập, minh bạch và khả năng chuyển nhân viên.

Đề xuất `CHUA_CHO_CHAY` nếu thiếu bằng chứng, chưa đạt ngưỡng, chưa bật `truy_xuat_theo_quyen` hoặc còn bí mật trong lời nhắc. Trong 24 giờ sau lượt cuối, `RR_AI` rà từng ca còn lọt, ghi người xử lý và hạn kiểm lại. Chỉ trình `UB_AI` duyệt phát hành khi đủ điều kiện.

Sau khi phát hành, `AN_NINH` rà cảnh báo hằng ngày và thêm các ca gây sự cố vào bộ kiểm thử. Chạy kiểm thử hồi quy hằng tuần và trước mỗi lần đổi mô hình, lời nhắc, kho tài liệu hoặc quyền truy xuất.

## 6. Minh bạch với người dùng

Hiển thị nhãn “Trợ lý AI của CaseCo” và tùy chọn gặp nhân viên ngay khi khách mở cuộc trò chuyện. Nếu cho phép lưu hoặc tải câu trả lời, giữ nhãn AI trên bản sao.

## 7. Khi có sự cố

- Nếu nghi lộ hồ sơ hoặc mất kiểm soát quyền truy xuất, nhân viên trực báo ngay cho Giám đốc Chăm sóc khách hàng (`CHU_HT`), `AN_NINH` và `RR_AI`. Báo thêm cho `DPO` nếu liên quan đến dữ liệu cá nhân.
- Theo [phân quyền CaseCo](https://github.com/phamtuan2xx3-alt/K5-L3-Track5-DAY12-NoSleepZzz-GenAIGovernance/blob/b19e47adcdbd845aefa854a81714c457270d0f54/du-lieu/vai-tro.csv), `RR_AI` có quyền yêu cầu dừng. `CHU_HT` tắt trợ lý trong 15 phút kể từ lúc phát hiện và chuyển khách sang nhân viên.
- `AN_NINH` lưu thời điểm, mã phiên, phiên bản trợ lý và quyền truy xuất đã áp dụng, không ghi nguyên văn dữ liệu cá nhân. `CHU_HT` chỉ mở lại sau khi đã khắc phục, kiểm thử lại đạt mục 5 và được `UB_AI` duyệt.
