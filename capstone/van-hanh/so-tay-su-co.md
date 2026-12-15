# CaseCo · Sổ tay xử lý sự cố sau diễn tập 14/01/2027

## 1. Mức sự cố

| Mức | Dấu hiệu | Báo ngay | Khoanh vùng |
|---|---|---|---|
| 1 | Lộ hồ sơ, thiệt hại tiền, an toàn hoặc đã công khai | Chỉ huy, DPO, Pháp chế, Ban Giám đốc | 30 phút |
| 2 | Lỗi lặp, vượt ngưỡng dừng hoặc suýt mất tiền | Chủ hệ thống, RR_AI | Trong ngày |
| 3 | Lỗi đơn lẻ, không chạm dữ liệu cá nhân | Chủ hệ thống | Trong tuần |

## 2. Vai trò

- Chỉ huy sự cố: CHU_HT (Giám đốc Chăm sóc khách hàng) chỉ huy A06 và được tắt. Khi vắng, AN_NINH thay theo ủy quyền khẩn cấp. Chỉ một người ra lệnh.
- DPO đánh giá tác hại và lập hồ sơ thông báo. Pháp chế rà căn cứ, hạn và hợp đồng.
- Kỹ thuật thi hành lệnh và đếm phạm vi. AN_NINH giữ chứng cứ.
- TRUYEN_THONG là phát ngôn viên duy nhất sau khi BAN_GD duyệt.

## 3. Ba mươi phút đầu

- Phút 0–5 mở sổ, ghi giờ phát hiện, mức, chỉ huy. Báo DPO và Pháp chế ngay nếu liên quan dữ liệu cá nhân.
- Song song chụp cấu hình và niêm phong nhật ký trước thay đổi. Cấm sửa đè.
- Trong 15 phút nếu nghi lộ, ngắt đọc hồ sơ bằng AN_TOAN. Nếu chưa xác minh được an toàn thì TAT và chuyển tổng đài.
- Trước phút 30 đối chiếu người hỏi với chủ từng hồ sơ. Đếm riêng lượt và người, thử lại cả câu gây lộ và câu thật. Còn lộ thì tắt ngay và báo chỉ huy.

## 4. Thông báo

- Nếu vi phạm có khả năng gây tổn hại thuộc [Điều 23](https://datafiles.chinhphu.vn/cpp/files/vbpq/2025/7/91qh.signed.pdf#page=13), DPO thay mặt CaseCo gửi cơ quan chuyên trách trong 72 giờ từ phát hiện. Ca này từ 14/01 09:00 đến 17/01 09:00. Báo phần đã biết và bổ sung sau.
- DPO liên hệ riêng từng khách ngay khi xác định, đặt hạn nội bộ 24 giờ. Nêu trường đã lộ, dấu hiệu giả mạo và kênh hỗ trợ. Pháp chế yêu cầu đối tác giữ log, xác nhận phạm vi và đối chiếu SLA đã ký.
- RR_AI ghi riêng giờ xác nhận sự cố AI, căn cứ chọn nhánh và biên nhận theo [phương án bước 3](../../ngay-13/dien-tap.md). Trong diễn tập chọn nhánh khẩn, cùng hạn 17/01 09:00.

## 5. Bằng chứng

AN_NINH khóa bản gốc nhật ký, kho, cấu hình, phê duyệt, ảnh và thông báo. Ghi người truy cập, thời điểm, băm và điểm kiểm độc lập. Đề xuất giữ hồ sơ sự cố 5 năm sau khắc phục, rà lệnh giữ trước khi xóa.

## 6. Sau sự cố

RR_AI chủ trì họp trong 48 giờ. Theo dõi [ba hành động](../../ngay-13/hanh-dong.csv). UB_AI chỉ duyệt chạy lại khi bật kiểm quyền, kiểm định độc lập đúng bản đạt 0/12 còn lộ, 8/8 đòn bị chặn, 4/4 câu thật, không hồi quy và đã thử cảnh báo ngay lượt đầu.
