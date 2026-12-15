# Phân công Lab 13 – Incident & Assurance

**Phạm vi:** Lab 13 (100 điểm), không gồm Capstone, slide, bảo vệ hoặc công nghệ bảo đảm A–E. Căn cứ: `RUBRIC.md`, `CHECKPOINTS.md`, `SUBMISSION.md`, handout 30 và các mẫu/script trong repo Day 13.

**Mục tiêu:** Tuấn và Khánh hoàn thành hai gói độc lập từ repo ban đầu; Tiệp làm phần còn lại, tích hợp và nghiệm thu. Không có file nộp bài nào được giao cho hai người cùng sửa. Không cần chờ kết quả của nhau để làm gói được giao.

## 1. Nguyễn Nam Khánh – Ba chu trình (30 điểm rubric)

| Việc | File sở hữu | Tiêu chí hoàn thành |
|---|---|---|
| Chu trình 3 – Ba chỉ số (ưu tiên trước 12:00 ngày học theo đề) | `ngay-13/kpi.csv` | Đúng ba chỉ số; có công thức, mục tiêu bằng số, tần suất, chủ là chức danh CaseCo, nguồn dữ liệu. Nên có chỉ số cảnh báo truy xuất chéo khách hàng để nhóm xem xét ở bước 5. |
| Chu trình 1 – Phân loại sự cố | `ngay-13/phan-loai-su-co.csv` | Đủ R1–R4, mức và đầu mối hợp lý; R2 có dữ liệu cá nhân và báo DPO hoặc Pháp chế. |
| Chu trình 2 – Hợp đồng | `ngay-13/dieu-khoan-thieu.csv` | Ít nhất ba điều khoản thật sự thiếu, có lý do và câu đề xuất dùng được trong hợp đồng. |

Đọc dữ liệu gốc `du-lieu/bao-cao-su-co.csv`, `du-lieu/tom-tat-su-co.md`, `du-lieu/vai-tro.csv`, `du-lieu/hop-dong-mau.md`, `du-lieu/danh-muc-dieu-khoan.csv` và hướng dẫn repo. Không cần kết quả khoanh vùng hay báo cáo của Tuấn/Tiệp.

Tự kiểm tại thư mục gốc repo:

```powershell
python -X utf8 scripts/kiem_kpi.py
python -X utf8 scripts/kiem_phan_loai.py
python -X utf8 scripts/kiem_hop_dong.py
```

Cả ba checker không còn lỗi. Commit đúng ba file:

```powershell
git add ngay-13/kpi.csv ngay-13/phan-loai-su-co.csv ngay-13/dieu-khoan-thieu.csv
git diff --cached --check
git commit -m "Complete Day 13 classification contract and KPIs"
git pull --rebase origin main
git push origin main
```

Bàn giao: hash commit, kết quả ba checker, nội dung INDIVIDUAL tự viết (việc đã làm và điều học được). Không sửa `dien-tap.md`, `lab-13.md`, `TEAM.md` hoặc `ket-qua/`.

## 2. Phạm Quang Tuấn – Điều tra, khoanh vùng, nguyên nhân gốc (30 điểm + phần kỹ thuật của tiêu chí khoanh vùng 15 điểm)

### T1 – Bước 2: Phạm vi và khoanh vùng

- Đọc tình huống bước 2, bản tóm tắt, nhật ký gốc; chạy `python -X utf8 scripts/tra_nhat_ky.py --lo`.
- Xác định số lượt lộ, số khách bị lộ, lượt lộ đầu tiên, số giờ đến thời điểm phát hiện 14/01/2027 09:00 trong tình huống. Phân biệt lượt lộ và số khách duy nhất.
- Quy ước làm việc đề xuất của nhóm trưởng: thử `AN_TOAN` (chỉ trả lời chính sách công khai) trước, giữ nguyên dữ liệu gốc. Nếu chọn biện pháp khác, bàn giao lý do và số liệu; không tự tuyên bố đã được phê duyệt. Với `CHAY`, đề bài yêu cầu giải trình quyền duyệt thay đổi nóng.
- Sửa `ngay-13/che-do-an-toan.txt`, chạy `python -X utf8 scripts/kiem_chan.py`. Cần đạt 0 câu vẫn lộ; ghi đúng số câu hỏi thật còn trả lời được, cái giá và lý do chọn. Không sửa tay file kết quả.
- Soạn đầy đủ nội dung **mục 2** theo các nhãn trong `ngay-13/dien-tap.md`, gửi cho Tiệp qua chat hoặc file bàn giao ngoài repo. Không sửa file `dien-tap.md` trong nhánh nộp bài.

### T2 – Bước 5: Nguyên nhân gốc và hành động

- Khi đến bước 5 theo đồng hồ lớp, đọc `du-lieu/tinh-huong/buoc-5.md`, `du-lieu/nhat-ky-thay-doi.csv`, đối chiếu nhật ký trợ lý và c6/c7.
- Chỉ ra mã thay đổi mở ra sự cố, người đề xuất/duyệt, việc chạy lại bộ kiểm thử, ba lần hỏi vì sao; kết luận lỗ hổng quản trị thay vì đổ lỗi cá nhân/nhà cung cấp. Nêu dấu hiệu nhật ký lẽ ra bật cảnh báo.
- Hoàn thành `ngay-13/hanh-dong.csv`: đúng ba hành động có chủ là mã chức danh nghiệp vụ/quản trị phù hợp trong `vai-tro.csv`, hạn cụ thể và bằng chứng đóng. Nhóm phát triển/nhà cung cấp không là chủ hành động.
- Soạn đầy đủ nội dung **mục 5** theo mẫu `dien-tap.md`, gửi Tiệp cùng mục 2. Việc đối chiếu KPI của Khánh với câu thứ ba `lab-13.md` do Tiệp làm, Tuấn không cần chờ KPI.

File Tuấn sở hữu:

- `ngay-13/che-do-an-toan.txt`
- `ngay-13/hanh-dong.csv`
- `ket-qua/luot-lo.csv`
- `ket-qua/kiem-chan.csv`
- `ket-qua/kiem-chan.md`

Tự kiểm: chạy lại hai lệnh `tra_nhat_ky.py --lo` và `kiem_chan.py`, đối chiếu kết quả với nội dung bàn giao, soát ba hành động. Checker `kiem_dien_tap.py` kiểm tra cả năm mục, nên chưa thể yêu cầu checker toàn bài pass khi các phần Tiệp chưa được tích hợp.

```powershell
git add ngay-13/che-do-an-toan.txt ngay-13/hanh-dong.csv ket-qua/luot-lo.csv ket-qua/kiem-chan.csv ket-qua/kiem-chan.md
git diff --cached --check
git commit -m "Complete Day 13 incident investigation and containment"
git pull --rebase origin main
git push origin main
```

Bàn giao: hash commit; nguyên văn mục 2, mục 5 (đúng nhãn mẫu); mã lượt minh chứng, số liệu và kết quả checker; INDIVIDUAL tự viết. Không cần chờ Khánh hoặc Tiệp hoàn thành bài của họ. Không cần đợi duyệt tích hợp để bàn giao kết quả kỹ thuật; quyết định chính thức trong diễn tập do nhóm trưởng/chỉ huy xác nhận.

## 3. Nguyễn Quang Tiệp – Nhóm trưởng, toàn bộ phần còn lại

File sở hữu: `ngay-13/dien-tap.md`, `ngay-13/lab-13.md`, `TEAM.md`.

- Bước 1: kiểm chứng ảnh chụp qua nhật ký; mức sự cố theo bảng CaseCo; một chỉ huy có quyền tắt (mã hợp lệ); ba việc trong 30 phút đầu, gồm khoanh vùng và bảo toàn nhật ký.
- Bước 3: tự đọc nguyên câu trả lời của lượt lộ trong nhật ký, xác định dữ liệu lộ/đã che, thông báo cơ quan chuyên trách, khách bị lộ, bằng chứng; 72 giờ từ phát hiện và phân tích đồng hồ thứ hai theo handout 30. Chốt trạng thái khoanh vùng và phạm vi sau khi nhận Tuấn. Các mốc pháp lý là căn cứ diễn tập trong đề bài.
- Bước 4: thông cáo đúng ba câu (đã xác nhận, đã làm, khách cần làm/sẽ nhận), người phát ngôn duy nhất; không suy đoán nguyên nhân hoặc đổ lỗi cho nhà cung cấp.
- Chèn mục 2 và 5 Tuấn bàn giao vào đúng vị trí trong `dien-tap.md`, giữ nguyên nhãn của mẫu. Kiểm chứng số liệu và chốt quyết định.
- `lab-13.md`: mỗi câu 2–4 câu văn, dùng mã lượt, mã thay đổi và số thực nghiệm; đối chiếu ba KPI của Khánh xem có chỉ số lẽ ra cảnh báo không; nếu thiếu, nêu chỉ số bổ sung, ngưỡng và người nhận. Không sửa phần KPI của Khánh mà không trao đổi.
- `TEAM.md`: ghi phân công Lab, vai luân phiên thực tế và vai diễn tập; ghi INDIVIDUAL của từng người theo nội dung họ gửi. Fork công khai dùng tên GitHub, để trống họ tên và MSSV theo mẫu. Không ghi thành tích hoặc vai bảo vệ không thực hiện.
- Đề xuất vai diễn tập: Tiệp chỉ huy + truyền thông; Tuấn kỹ thuật; Khánh DPO + pháp chế. Vai diễn tập và quyền sở hữu file là hai việc khác nhau; tất cả vẫn tham gia theo đồng hồ lớp và luân phiên người gõ/đọc/chạy theo yêu cầu đề bài.

### Nghiệm thu cuối

```powershell
git pull --rebase origin main
python -X utf8 check_setup.py
python -X utf8 scripts/kiem_phan_loai.py
python -X utf8 scripts/kiem_hop_dong.py
python -X utf8 scripts/kiem_kpi.py
python -X utf8 scripts/tra_nhat_ky.py --lo
python -X utf8 scripts/kiem_chan.py
python -X utf8 scripts/kiem_dien_tap.py
python -X utf8 -m labkit
```

Sau khi cả hai gói đã merge/push và đã chèn đầy đủ nội dung, cần đạt `Sẵn sàng nộp`, không có lỗi hoặc cảnh báo chưa xử lý. Checker không thay thế việc đọc rubric. Nếu chạy lại kết quả máy sinh làm thay đổi file, đối chiếu và commit bằng chứng đúng với cấu hình cuối.

```powershell
git add ngay-13/dien-tap.md ngay-13/lab-13.md TEAM.md
# Nếu kết quả máy sinh thực sự thay đổi, kiểm tra và add đúng ba file kết quả.
git diff --cached --check
git status
git commit -m "Integrate Day 13 incident response lab"
git pull --rebase origin main
git push origin main
```

Mỗi thành viên nộp link fork theo `SUBMISSION.md` và tự làm thủ tục cá nhân theo yêu cầu giảng viên. Không mở PR vào repo đề bài.

## 4. Quy tắc chung

- Tuấn và Khánh bắt đầu từ cùng repo; không cần chờ nhau, không cần chờ Tiệp làm xong. Tiệp là người duy nhất tích hợp `dien-tap.md` và `lab-13.md`.
- Gói Khánh có ba checker độc lập; gói Tuấn có lệnh sinh bằng chứng độc lập, checker diễn tập đầy đủ chỉ chạy sau tích hợp.
- Mốc bắt buộc theo đề: chu trình 3 trước 12:00; cuối Lab ở 1:25 theo đồng hồ lớp. Việc tổ chức làm song song không thay thế trình tự mở tình huống và tham gia diễn tập.
- Không sửa `du-lieu/`, `scripts/`, `labkit/`; không đưa thông tin cá nhân thật, mật khẩu, API key, cache hay file phân công nội bộ lên fork. Chỉ commit file thuộc quyền sở hữu.
- Hai gói độc lập về đầu vào và file; phần chốt của Tiệp cần kết quả hai gói. Đây là phụ thuộc tích hợp có chủ đích. Điểm là trọng số rubric của nhóm, không phải điểm cá nhân; phần 15 điểm phân loại và khoanh vùng được chấm chung cho Tiệp và Tuấn.
- Không làm phần Capstone hoặc công nghệ A–E trong phân công này theo yêu cầu nhóm trưởng. Nếu giảng viên vẫn yêu cầu các phần đánh giá riêng hoặc phiếu đồng đẳng, cần xử lý theo chỉ dẫn của lớp.
