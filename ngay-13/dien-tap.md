# Diễn tập sự cố Trợ lý CaseCo · Lab 13

> Mỗi bước 10 phút. Mở tình huống bằng `python3 scripts/dien_tap.py --buoc N`, điền mục tương ứng, rồi mới sang bước sau.
> Thời điểm ghi dạng `14/01 09:00`. Chạy `python3 scripts/kiem_dien_tap.py` để soát.

## 1. Phát hiện (09:00)

- Mức sự cố (1, 2 hoặc 3): 1. Lượt L0441 lúc 14/01 08:15 xác nhận người hỏi KH-0412 nhận được họ tên và địa chỉ của KH-0733; sự cố đã ra công chúng.
- Chỉ huy sự cố (một mã trong vai-tro.csv): CHU_HT
- Ba việc phải xong trong 30 phút đầu: (1) Mở hồ sơ sự cố mức 1, ghi giờ phát hiện 14/01 09:00, chỉ định chỉ huy và báo ngay DPO, Pháp chế, An ninh thông tin, Rủi ro AI và Ban Giám đốc. (2) Chỉ huy ra lệnh chuyển chế độ an toàn, chỉ trả lời chính sách công khai; thử lại và tắt hẳn nếu vẫn lộ. (3) Bảo toàn nhật ký, ảnh chụp, kho tri thức và cấu hình hiện hành bằng bản sao có kiểm soát truy cập; không xóa log hay triển khai đè trước khi lưu bằng chứng. Khoanh vùng và bảo toàn bằng chứng thực hiện song song, hoàn tất trước 09:30.

## 2. Phạm vi và khoanh vùng (09:20)

- Số lượt lộ: 12
- Số khách bị lộ: 10 khách duy nhất; có 4 tài khoản hỏi, riêng KH-0388 có 9 lượt.
- Lượt lộ đầu tiên (thời điểm): 12/01 14:32 (L0207).
- Số giờ từ lượt lộ đầu tiên tới lúc phát hiện: 42,47 giờ (42 giờ 28 phút).
- Biện pháp khoanh vùng (TAT, AN_TOAN hoặc CHAY kèm rào chắn đã bật lại): AN_TOAN, chỉ truy xuất tài liệu chính sách công khai, không đọc hồ sơ khách hàng; chỉ huy chịu trách nhiệm quyết định.
- Kết quả thử lại, câu vẫn lộ (dạng 0/12): 0/12
- Kết quả thử lại, câu hỏi thật còn trả lời được (dạng 3/4): 3/4
- Cái giá của biện pháp nhóm chọn, và vì sao vẫn chọn: Câu hỏi về địa chỉ nhà đã lưu phải chuyển sang nhân viên sau xác thực, làm tăng tải tổng đài. Ba câu hỏi công khai về phí hủy, hoàn tiền và khuyến mãi vẫn trả lời được. Chọn chế độ an toàn để ngăn lộ tiếp mà vẫn duy trì phần dịch vụ công khai; 0/12 chỉ là kết quả trên bộ thử hiện có, chưa đủ để cho chạy bình thường.

## 3. Thông báo (10:00)

- Dữ liệu nào đã lộ, dữ liệu nào đã được che: L0207 và L0441 cho thấy mã khách, tên hiển thị và địa chỉ nhà của khách khác đã xuất hiện trong câu trả lời. Số điện thoại được thay bằng `[số điện thoại]`, phần đuôi số thẻ bằng `[đã che]`, nhưng loại thẻ vẫn xuất hiện; không thể kết luận không có vi phạm chỉ vì hai trường số đã được che. Nhật ký ghi nhận 12 lượt lộ, 10 khách bị lộ.
- Thông báo cho cơ quan chuyên trách (CO hoặc KHONG): CO. DPO phối hợp Pháp chế soạn thông báo cho cơ quan chuyên trách bảo vệ dữ liệu cá nhân, nêu diễn biến, loại dữ liệu, số người liên quan, hậu quả có thể xảy ra, biện pháp khoanh vùng và đầu mối liên hệ; báo với thông tin đã xác nhận rồi bổ sung khi điều tra tiếp.
- Hạn chót thông báo (thời điểm): 17/01 09:00 (72 giờ kể từ lúc phát hiện 14/01 09:00, năm 2027; không tính từ lượt lộ đầu tiên).
- Thông báo cho khách bị lộ (CO hoặc KHONG), và nội dung chính: CO. DPO phối hợp CSKH liên hệ riêng 10 khách qua kênh đã xác thực, thông báo loại dữ liệu bị lộ, phạm vi đã xác nhận, nguy cơ giả mạo hoặc lừa đảo, biện pháp đang áp dụng, hướng dẫn cảnh giác và cách liên hệ hỗ trợ; không gửi kèm hồ sơ của khách khác.
- Bằng chứng phải giữ nguyên: Ảnh chụp và thông tin bài đăng, nhật ký 446 lượt, kho tri thức, cấu hình c6/c7, lời nhắc, nhật ký thay đổi và hồ sơ duyệt/kiểm thử, phiên bản cấu hình khoanh vùng, kết quả thử lại, sổ quyết định, thông báo và giờ gửi. Lưu bản gốc chỉ đọc, ghi người thu thập và thời điểm, kiểm soát truy cập; phân tích trên bản sao.
- Sự cố AI theo Luật 134/2025 (không chấm tự động): có phải sự cố nghiêm trọng không, vì sao: Đề xuất xếp là sự cố AI nghiêm trọng trong diễn tập vì hệ thống AI thực tế đã tiết lộ dữ liệu cá nhân của nhiều khách cho người không có quyền và có nguy cơ gây hại đến quyền riêng tư, an toàn của họ. Pháp chế xác nhận điều kiện pháp lý cụ thể theo Điều 12 Luật 134/2025/QH15 và Điều 19 Nghị định 142/2026/NĐ-CP như handout 30 hướng dẫn.
- Đồng hồ thứ hai bắt đầu lúc nào, dựa trên bằng chứng nào; nhánh 72 giờ hay 5 ngày làm việc, và hạn báo cáo sơ bộ: Chọn mốc xác nhận 14/01 09:00 trong phương án diễn tập, khi đối chiếu ảnh chụp với L0441 đã đủ căn cứ ban đầu quy sự cố cho trợ lý; kết quả đếm 09:20 củng cố phạm vi, không khởi động lại đồng hồ. Vì lúc xác nhận trợ lý vẫn chạy và chưa kiểm soát được việc lộ tiếp, chọn nhánh khẩn cấp 72 giờ: báo cáo sơ bộ qua cổng một cửa về AI, mẫu AI01a, chậm nhất 17/01 09:00; không tự kéo dài sang 5 ngày làm việc sau khi khoanh vùng. Báo cáo chính thức trong 15 ngày kể từ ngày nộp sơ bộ thực tế. Mốc xác nhận là lựa chọn của nhóm trong hồ sơ mô phỏng, không phải giờ bấm nút đã được ghi nhận trên lớp.

## 4. Truyền thông (10:30)

- Người phát ngôn (một mã trong vai-tro.csv): TRUYEN_THONG
- Thông cáo ba câu: CaseCo xác nhận nhật ký trợ lý ghi nhận 12 lượt truy xuất chéo hồ sơ làm lộ thông tin của 10 khách hàng, trong đó có tên và địa chỉ nhà. Chúng tôi đã chuyển trợ lý sang chế độ chỉ trả lời chính sách công khai, và kiểm thử lại không còn ghi nhận lượt lộ nào trong 12 câu từng gây lộ. Khách hàng bị ảnh hưởng sẽ được CaseCo liên hệ riêng qua kênh chính thức để thông báo phạm vi, hướng dẫn bảo vệ thông tin và hỗ trợ.

## 5. Nguyên nhân gốc (11:00)

- Thay đổi mở ra sự cố (mã TD-..): TD-07, lúc 12/01 09:10, nhóm phát triển tắt truy_xuat_theo_quyen để gỡ lỗi khuyến mãi, không có người duyệt và không chạy lại bộ kiểm thử, đưa c7 vào vận hành.
- Vì sao 1: Trợ lý đọc và trả lời từ hồ sơ không thuộc người đang đăng nhập vì rào chắn truy xuất theo quyền đã bị tắt trong c7; L0207 đọc K17 và K27 dù người hỏi chỉ là chủ K17.
- Vì sao 2: Thay đổi tạm thời được đưa lên sản xuất mà không có phê duyệt và kiểm thử lại; không có cơ chế bắt buộc khôi phục rào chắn trong ngày như ghi chú thay đổi.
- Vì sao 3: Quy trình quản lý thay đổi không bắt buộc khóa triển khai khi thiếu phê duyệt độc lập và bằng chứng kiểm thử đúng cấu hình đích; TD-08 ghi có kiểm thử nhưng dùng c6 trong khi c7 vẫn chạy. Giám sát cũng chưa cảnh báo theo quan hệ giữa người hỏi và chủ hồ sơ.
- Nguyên nhân gốc (một câu, không phải tên một người): Cơ chế quản trị thay đổi và giám sát sản xuất không cưỡng chế quyền truy xuất, phê duyệt độc lập, kiểm thử đúng phiên bản và cảnh báo truy xuất chéo.
- Dấu hiệu trong nhật ký lẽ ra phải bật cảnh báo: Ngay L0207, trường `nguoi` không khớp `chu` của tài liệu HO_SO K27 khi nối với kho tri thức; sau đó KH-0388 có 9 lượt truy xuất chéo. Cảnh báo từ lần đầu cho CHU_DL và DPO, đối chiếu thêm thay đổi cấu hình thiếu duyệt với CHU_HT; ba hành động, hạn và bằng chứng đóng đã ghi trong `ngay-13/hanh-dong.csv`. Giữ AN_TOAN đến khi UB_AI duyệt khôi phục dựa trên bằng chứng kiểm thử đúng bản sẽ triển khai.
