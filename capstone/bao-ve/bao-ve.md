# OneOne · Bảo vệ quản trị dữ liệu và AI của CaseCo

## 1. Ba chỗ không khớp giữa các ngày, và cách đã sửa

| # | Chỗ không khớp | Đã sửa |
|---|---|---|
| 1 | Ngày 12 yêu cầu ngắt trợ lý trong 15 phút khi nghi lộ. Ngày 13 đặt hạn khoanh vùng 30 phút. | [Sổ tay mục 3](../van-hanh/so-tay-su-co.md) tách hạn ngắt đọc hồ sơ khỏi hạn xác minh phạm vi và thử lại. |
| 2 | Ma trận Ngày 11 quy định duyệt thay đổi cho A10. TD-07 của A06 lại có thể tắt rào chắn mà không có người duyệt. | [Charter](../van-hanh/charter-v0.md) mở rộng điều kiện chặn triển khai sang A06, gồm cả sửa nóng. [Hành động thứ ba](../../ngay-13/hanh-dong.csv) giao RR_AI kiểm tra cả trường hợp TD-08 thử sai bản. |
| 3 | Lịch Ngày 5 cho xóa chat sau 24 tháng có ngoại lệ giữ pháp lý. Nếu áp dụng máy móc cho hồ sơ sự cố Ngày 6 thì có thể mất bằng chứng. | [Sổ tay mục 5](../van-hanh/so-tay-su-co.md) tách hồ sơ đã niêm phong khỏi chat vận hành. AN_NINH giữ bản tối thiểu cần thiết, rà lệnh giữ với Pháp chế trước khi xóa. |

## 2. Kịch bản 7 phút

Nhóm đã duyệt kịch bản và phân công theo [TEAM](../../TEAM.md). Thành viên 3 phụ trách ghi câu hỏi.

| Phần | Phút | Người trình bày | Ý chính |
|---|---|---|---|
| Sự cố | 0–1 | Thành viên 2 | Từ TD-07 đến L0207, hai chỗ có thể ngăn hoặc phát hiện sớm là duyệt cấu hình và đối chiếu chủ hồ sơ. |
| Hiện trạng | 1–2 | Thành viên 3 | A05, A08, A10 tác động đến sinh kế. A06 đã đọc chéo. Bảo vệ dữ liệu đang ở mức 2. |
| Khung quản trị | 2–4 | Thành viên 1 | Đi theo một hồ sơ từ lúc nhập kho đến lúc trả lời và đối chiếu ai chịu trách nhiệm khi có hại. |
| Năm ưu tiên | 4–5 | Thành viên 3 | Theo quý, kiểm tra khả năng báo sớm, kiểm soát phát hành, nhà cung cấp, tác động và phục hồi. |
| Chi phí và chỉ số | 5–6 | Thành viên 2 | Trần 240 triệu đồng mua được sáu tháng công, giám sát và hai lần kiểm định. |
| Quyết định | 6–7 | Thành viên 1 | Xin ký trần chi năm 2027 và giao RR_AI báo cáo theo quý. |

## 3. Slide và quyết định cần ký

- Nhóm đã duyệt [bản PDF](slide.pdf) và [bảy slide trình chiếu ngoại tuyến](slide.html). Mở tệp HTML trong trình duyệt và dùng phím mũi tên để chuyển trang.
- Đề xuất Chủ tịch HĐQT ký ngày 14/01/2027 phê duyệt kế hoạch kiểm soát rủi ro AI năm 2027 với trần 240 triệu đồng và giao RR_AI báo cáo hằng quý.

### Ba câu hỏi chuẩn bị trước

1. **Ai chịu trách nhiệm nếu lộ lần nữa?** Giám đốc Chăm sóc khách hàng chịu trách nhiệm về A06 và ra lệnh ngắt. CHU_DL đặt quyền trước truy xuất. Với L0207, K27 phải bị loại vì người hỏi không phải chủ hồ sơ. UB_AI chỉ duyệt mở lại sau kiểm định độc lập.
2. **Kinh phí lấy từ đâu?** Dự toán [lộ trình](../van-hanh/lo-trinh.md) từ ngân sách vận hành và kiểm soát rủi ro gồm 180 triệu nhân sự, 36 triệu giám sát và 24 triệu kiểm định. Cần xác nhận đơn giá và nguồn trước khi giải ngân.
3. **Căn cứ cho P1?** [Điều 23 Luật 91/2025/QH15, bản ký trên Cổng Chính phủ](https://datafiles.chinhphu.vn/cpp/files/vbpq/2025/7/91qh.signed.pdf#page=13) quy định nghĩa vụ thông báo trong 72 giờ từ khi phát hiện đối với vi phạm thuộc phạm vi điều này. Cảnh báo từ lần đọc chéo đầu tiên và mục tiêu 5 phút là biện pháp nội bộ CaseCo đề xuất để hỗ trợ nghĩa vụ đó.

## 4. Hỏi đáp bảo vệ · nội dung nhóm đã rà soát

Nhóm đã trao đổi và thống nhất cách trả lời ba câu hỏi dưới đây trong buổi rà soát nội bộ.

| Câu hỏi nhóm đã rà soát | Câu trả lời đã thống nhất | Bằng chứng |
|---|---|---|
| Tại sao không để AN_TOAN dài hạn? | Cả 12 câu gây lộ đều bị chặn, nhưng khách muốn tra địa chỉ nhà phải chuyển sang nhân viên. Giám đốc Chăm sóc khách hàng cần đo số lượt chuyển và thời gian chờ. Bốn câu thử chưa đủ để dự báo tải tổng đài. | [Kết quả thử](../../ket-qua/kiem-chan.md) |
| Tại sao BOM chỉ đạt 50 điểm? | Hồ sơ thiếu phiên bản (20 điểm), nguồn huấn luyện (15), kết quả đo riêng cho mô hình (10) và kiến trúc (5). Nếu NovaLM cung cấp bằng chứng cho hai mục đầu, điểm sẽ tăng từ 50 lên 85. Kết quả 8/8 của cả trợ lý không đo riêng NovaLM. | [BOM](../../cong-nghe/novalm-mlbom.json) và [trọng số](../../cong-nghe/kiem_bom.py) |
| Kiểm thử lại có đủ để mở A10 không? | Chưa đủ. Tỷ số của nhóm nữ nội thành là 0,72, dưới ngưỡng 0,80. Trưởng phòng Tuyển dụng tài xế cần rà các hồ sơ có nguy cơ bị loại nhầm, bố trí người xem xét khiếu nại và trình kết quả kiểm định độc lập cho UB_AI. | [Model card](../khung-ai/model-card.md) và [trách nhiệm](../khung-ai/trach-nhiem.md) |

## 5. Các chỉnh sửa từ diễn tập và rà soát nhóm

Nhóm đã đối chiếu hai phát hiện trong diễn tập với nhật ký và duyệt các chỉnh sửa dưới đây.

| Phát hiện | Thay đổi đã ghi vào tài liệu | Giới hạn của bằng chứng |
|---|---|---|
| L0207 xuất hiện trước phát hiện 42 giờ 28 phút | [KPI](../van-hanh/kpi.csv) đo độ trễ và cảnh báo ngay lần đầu. | Thời gian nhận cảnh báo thật chưa được đo. |
| TD-08 dùng kết quả trên c6 khi đang chạy c7 | [Sổ tay](../van-hanh/so-tay-su-co.md) yêu cầu đối chiếu bản đích và kiểm thử độc lập. | Chưa có biên bản UB_AI cho chạy lại. |
