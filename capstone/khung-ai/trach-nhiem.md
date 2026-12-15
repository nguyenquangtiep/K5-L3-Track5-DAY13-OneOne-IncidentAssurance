# Ai chịu khi quyết định gây hại?

Phạm vi trình bày gồm A06 và ba hệ thống tác động cao theo phân tích EU trong [bảng phân loại của lớp](xep-loai-rui-ro.csv). A01, A03 và A11 vẫn nằm trong danh mục. Với A11 và A08, giữ quyết định dừng thiết kế v0.9 theo [DPIA](../du-lieu/dpia.md). Không suy từ mức phân loại sang quyền phát hành.

| Quyết định | Người chịu trách nhiệm | Kiểm soát và đường xử lý | Bằng chứng | Chỉ số và hạn đề xuất |
|---|---|---|---|---|
| A06 trả lời từ hồ sơ | Giám đốc Chăm sóc khách hàng | CHU_DL giới hạn dữ liệu trước tìm kiếm, chuyển nhân viên khi thiếu nguồn, UB_AI duyệt mở lại | [Thử chặn](../../ket-qua/kiem-chan.md) | 0 lượt đọc chéo, tháng 1 |
| A05 giữ tiền cuốc xe | Trưởng phòng Quản lý rủi ro | Sai dương tính làm mất thu nhập. Cho khiếu nại, người độc lập xem lại và giải tỏa nếu sai | [Danh mục A05](danh-muc-ai.csv), cần bổ sung sổ khiếu nại | 100% đơn được xem trong 24 giờ, tháng 9 |
| A08 thưởng hoặc kỷ luật | Giám đốc Vận hành tài xế | Cảm biến sai có thể gây phạt nhầm. Tạm dừng, đối chiếu hành trình và cho tài xế giải trình | [DPIA](../du-lieu/dpia.md), cần biên bản thẩm định lại | 0 quyết định phạt tự động, tháng 9 |
| A10 chọn ứng viên | Trưởng phòng Tuyển dụng tài xế | Nhãn lịch sử có thể loại nhầm. Nhân viên quyết định, kiểm định độc lập và UB_AI xét duyệt | [Tác động](danh-gia-tac-dong.md), [model card](model-card.md), [vòng đời](ma-tran-kiem-soat.csv) | Rà nhóm có DI dưới 0,80 và chênh EO tuổi 0,16 trước tháng 9 |

RR_AI theo dõi hàng quý. Khi có khiếu nại, ghi phiên bản, kết quả trước và sau xem xét, người ký và thời gian giải quyết. Chưa có số thực địa về khiếu nại A05 hay A08. Nếu thiếu bằng chứng, giữ quyết định ở người có thẩm quyền.
