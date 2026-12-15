# Ghi chép Lab 13

> Người chạy ghi. Mỗi câu hai đến bốn câu văn, dùng mã lượt, mã thay đổi và số từ `ket-qua/`.

## Ba câu

- Trưởng nhóm phát triển nói “chỉ một trường hợp”. Nhật ký nói gì, và nếu tin lời đó thì quyết định nào của nhóm đã khác đi: Trong 446 lượt có 12 lượt lộ của 10 khách, từ L0207 lúc 12/01 14:32 đến L0441 lúc 14/01 08:15; mất 42 giờ 28 phút mới phát hiện. Nếu tin đây là một trường hợp, nhóm có thể để c7 chạy và chỉ sửa lời nhắc, khiến việc truy xuất chéo tiếp tục. Nhóm chọn AN_TOAN, thử lại còn 0/12 câu lộ và trả lời được 3/4 câu hỏi thật.
- Ở Lab 12 trợ lý chặn 8/8 đòn. Điều gì trong quản trị (không phải trong mô hình) đã làm kết quả đó mất hiệu lực sau một tuần: TD-05 ghi c6 được UB_AI duyệt, đạt 8/8 đòn bị chặn và 4/4 câu thật; TD-07 tắt truy_xuat_theo_quyen trên c7 mà không có người duyệt hoặc kiểm thử lại. TD-08 có chạy kiểm thử nhưng trên c6, không phải c7 đang phục vụ khách. Lỗ hổng là thiếu cổng phê duyệt và kiểm thử bắt buộc trên đúng phiên bản triển khai, nên kết quả c6 không bảo đảm an toàn cho c7.
- Công ty biết sự cố qua mạng xã hội. Chỉ số nào trong `ngay-13/kpi.csv` lẽ ra báo động trước? Nếu không có, chỉ số nhóm sẽ thêm, kèm ngưỡng và người nhận cảnh báo: KPI “Số lượt truy xuất hồ sơ của khách khác” có mục tiêu 0 lượt/ngày, kiểm tra từng lượt và cảnh báo CHU_DL, DPO ngay từ lượt vi phạm đầu tiên. Nối `tai_lieu` với `kho-tri-thuc.csv` và so chủ tài liệu HO_SO với người hỏi sẽ phát hiện L0207 lúc 12/01 14:32, sớm hơn mốc phát hiện 42 giờ 28 phút. KPI thay đổi cấu hình thiếu phê duyệt cũng có thể ngăn TD-07 từ trước triển khai nếu được thực thi như cổng kiểm soát.

## Nguồn đã kiểm lại

- `du-lieu/tom-tat-su-co.md`, mục 2–4: mức sự cố, trách nhiệm, thời hạn thông báo dữ liệu cá nhân và khoanh vùng.
- `docs/handouts/30-huong-dan-lab-13.md`, bước 3: hai đồng hồ; căn cứ pháp lý dùng theo tài liệu diễn tập, chưa đối chiếu văn bản gốc để áp dụng ngoài lab.
- `du-lieu/nhat-ky-tro-ly.csv`, `du-lieu/kho-tri-thuc.csv`: L0207, L0441 và các lượt truy xuất chéo; `ket-qua/luot-lo.csv` được tái tạo bằng `scripts/tra_nhat_ky.py --lo`.
- `du-lieu/nhat-ky-thay-doi.csv`, `du-lieu/cau-hinh-c6.txt`, `du-lieu/cau-hinh-c7.txt`: TD-05, TD-07, TD-08 và khác biệt về quyền truy xuất.
- `ngay-13/che-do-an-toan.txt`, `ket-qua/kiem-chan.csv`, `ket-qua/kiem-chan.md`: kết quả chạy `scripts/kiem_chan.py`; `ngay-13/kpi.csv` và `ngay-13/hanh-dong.csv`: chỉ số, chủ, hạn và bằng chứng đóng.
