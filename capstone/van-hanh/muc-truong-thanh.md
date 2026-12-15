# Mức trưởng thành governance của CaseCo · Nhóm GI

> Tự chấm theo handout 07 của repo Ngày 2. Điểm 1–5. Mọi điểm từ 2 trở lên phải có bằng chứng là **đường dẫn tới một file trong repo** ("cho tôi xem"); không có file thì là 1.

| Chiều | Điểm (1–5) | Bằng chứng (đường dẫn file) | Bước tiếp theo |
|---|---|---|---|
| Vai trò | 2 | `ngay-02/lab-hoi-dong.md` và `TEAM.md` (đã phân công Owner, Steward, DPO, Custodian và RACI cho 5 quyết định) | Lập danh mục tài sản dữ liệu ghi rõ owner, steward, custodian cho từng bảng dữ liệu của CaseCo trong `capstone/van-hanh/raci.md`. |
| Cơ quan và quyết định | 2 | `capstone/quyet-dinh/0002-sms-khuyen-mai-theo-tuyen.md` và `capstone/quyet-dinh/0003-chia-se-doi-tac-bao-hiem.md` | Ban hành `capstone/van-hanh/so-do-governance.md` quy định rõ 4 tầng quyết định, thành phần, nhịp họp và tín hiệu leo thang. |
| Chính sách và tiêu chuẩn | 1 | Chưa có văn bản chính sách hay tiêu chuẩn được ban hành trong `capstone/chinh-sach/` | Viết và ban hành 1 chính sách cùng 1 tiêu chuẩn cho dữ liệu chuyến đi trong `capstone/chinh-sach/`, kèm người duyệt và chỉ số đo tuân thủ. |
| Metadata và glossary | 1 | Chưa có file glossary hay metadata trong repo (mới nêu nhu cầu định nghĩa điểm đón, điểm trả trong `ngay-02/lab-hoi-dong.md`) | Thống nhất định nghĩa thuật ngữ cốt lõi (điểm đón, điểm trả, tuyến lặp lại) và tạo danh mục metadata có owner. |
| Chất lượng dữ liệu | 1 | Chưa có quy tắc chất lượng dữ liệu kèm ngưỡng và người đọc định kỳ (mới có điều kiện lọc SĐT rác cho chiến dịch trong `capstone/quyet-dinh/0002-sms-khuyen-mai-theo-tuyen.md`) | Ban hành quy tắc chất lượng cho dữ liệu chuyến đi (định dạng SĐT E.164, ngưỡng lỗi tối đa) kèm người đọc và tần suất kiểm tra. |
| Bảo vệ dữ liệu cá nhân | 2 | `capstone/quyet-dinh/0003-chia-se-doi-tac-bao-hiem.md` (đã có DPO tham gia thẩm định căn cứ pháp lý theo Luật 91/2025/QH15) | Hoàn tất phiếu rà soát pháp lý, kiểm thử cơ chế opt-out và lập hồ sơ đánh giá tác động xử lý dữ liệu cá nhân theo Điều 21 Luật 91/2025/QH15. |

Chiều nhóm muốn nâng trước khi hết khóa, và vì sao: Bảo vệ dữ liệu cá nhân và Chính sách và tiêu chuẩn — vì CaseCo đang xử lý dữ liệu vị trí và số điện thoại hành khách (rủi ro pháp lý cao theo Luật 91/2025/QH15), cần có chính sách/tiêu chuẩn ban hành chính thức và hồ sơ đánh giá tác động trước khi triển khai các chiến dịch như MKT-07.
