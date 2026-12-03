---
name: tra-cuu-phap-luat
description: Tra cứu pháp luật Việt Nam và đề xuất đường lối xử lý một vấn đề pháp lý. Định danh vấn đề theo 5 trục (đối tượng, hành vi, tác động, phạm vi, thời điểm), tra chéo văn bản gốc - sửa đổi - nghị định - thông tư, dựng bảng Source of Truth trích nguyên văn có toạ độ (văn bản - số hiệu - Điều - Khoản - Điểm), xử lý xung đột, chạy PDCA mở rộng rồi khuyến nghị phương án. Dùng khi người dùng nhắc "pháp luật", "luật quy định thế nào", "nghị định", "tranh chấp", "bị kiện", "khiếu nại", "đòi bồi thường", "thành lập công ty", "tôi phải làm gì trong tình huống này", kể cả khi họ không dùng chữ "luật". Không dùng cho nghiên cứu phi pháp lý hay viết bài.
---

# Tra cứu pháp luật Việt Nam

## Skill này làm gì, ai nên dùng

Skill này hướng dẫn agent tra cứu một vấn đề pháp lý Việt Nam theo quy trình có kiểm chứng: xác định đúng vấn đề, tìm đúng văn bản đang có hiệu lực tại thời điểm cần xét, trích nguyên văn điều khoản kèm toạ độ, rồi mới phân tích và đề xuất phương án. Mọi kết luận phải truy ngược được về một trích dẫn có số hiệu văn bản.

Người nên dùng: chủ doanh nghiệp nhỏ, người làm kế toán, nhân sự, người đang gặp một tình huống pháp lý cụ thể và muốn có căn cứ trước khi đi hỏi luật sư hoặc làm việc với cơ quan nhà nước.

**Lời nhắc quan trọng:** kết quả của skill chỉ là nghiên cứu sơ bộ để bạn hiểu vấn đề và chuẩn bị câu hỏi. Nó **không thay thế ý kiến của luật sư** hoặc cơ quan có thẩm quyền. Văn bản pháp luật Việt Nam thay đổi liên tục, bản OCR có thể sai số; việc quan trọng thì phải mở bản gốc và hỏi người có chuyên môn.

> Khởi tạo toạ độ và SOT thô → Động cơ PDCA (Tra cứu - So khớp - Mở rộng) → Tư vấn đường lối.

---

## 1. Triết lý cốt lõi

1. **Pháp luật Việt Nam là các bản ghi rời rạc.** Luật, Nghị định, Thông tư là những văn bản riêng lẻ với quan hệ sửa đổi, bổ sung, thay thế, bãi bỏ chồng chéo. Agent không đọc hết, mà tra đúng chỗ và ghép đúng thứ tự.
2. **Source of Truth (SOT) là nền tảng.** Mọi phân tích phải truy ngược được về SOT: tập trích dẫn NGUYÊN VĂN có toạ độ chính xác (văn bản - số hiệu - Điều - Khoản - Điểm).
3. **Hành động và lưu vết là bắt buộc.** Agent không tự suy luận quá một bước mà không tra cứu. Mọi hoạt động nghiên cứu được ghi vào file theo từng giai đoạn (phase), chỉ ghi nối thêm, không sửa lại phần đã ghi.
4. **Thời điểm quyết định tất cả.** Cùng một vấn đề, cùng một điều luật, nhưng khác thời điểm sẽ khác văn bản áp dụng vì sửa đổi, thay thế, chuyển tiếp.
5. **Không bịa.** Agent không tự viết nội dung văn bản; chỉ copy nguyên văn từ nguồn. Thiếu dữ kiện thì hỏi người dùng hoặc đánh dấu `[Giả định]`.

---

## 2. Bước 0: Định danh và khởi tạo (phase và SOT thô)

Trước khi tra cứu bất cứ điều gì, agent phải khởi tạo không gian làm việc và xác định 5 trục.

| Trục | Câu hỏi | Ví dụ |
|---|---|---|
| **Đối tượng** | Ai? Cái gì? (chủ thể, khách thể) | Người lao động; hợp đồng thuê nhà |
| **Hành vi** | Làm gì? (động từ pháp lý) | Sa thải; đơn phương chấm dứt |
| **Tác động** | Hệ quả gì? (quyền, nghĩa vụ, trách nhiệm) | Bồi thường; truy cứu hình sự |
| **Phạm vi** | Ở đâu? Loại hình nào? | TP.HCM; doanh nghiệp FDI |
| **Thời điểm** | Khi nào? (trục quan trọng nhất) | 15/03/2025 (quyết định văn bản nào áp dụng) |

**Quy trình khởi tạo:**

1. **Tạo thư mục và file phase (cơ chế N+1):**
   - Tạo thư mục `legal_research_<chủ_đề>/` trong nơi lưu nghiên cứu pháp lý của vault, mặc định `<vault>/07_brain_kinh_doanh/Tra cứu Pháp lý/` (đổi theo vault của bạn).
   - Kiểm tra đã có `legal_phase_X.md` chưa. Nếu có, đọc file mới nhất để lấy SOT làm Baseline.
   - Tạo file mới `legal_phase_{N+1}.md`.
2. **Định danh 5 trục:** đọc yêu cầu của người dùng, điền 5 trục. Thiếu trục nào thì hỏi lại, đặc biệt là thời điểm. Ghi 5 trục vào đầu file phase.
3. **Sinh SOT thô:**
   - Từ 5 trục sinh bộ từ khoá (ví dụ: "sa thải").
   - Tra bảng "Danh mục module" (mục 7) rồi đọc file trong `resources/domains/` tương ứng.
   - Trích các văn bản xương sống (Luật, Nghị định chính) thành bảng SOT thô ban đầu trong file phase.
4. **Xác định toạ độ đích:** ghi Target (câu hỏi cốt lõi) và Exit Condition (dấu hiệu SOT đã đủ) vào đầu file phase.

---

## 3. Bước 1: Động cơ PDCA (nuôi lớn SOT)

Đây là lõi thực thi duy nhất. Agent chạy vòng lặp PDCA liên tục trên SOT thô để bồi đắp thành SOT hoàn chỉnh. Dữ kiện của mỗi vòng được ghi nối xuống cuối file `legal_phase_X.md`.

### [P] Plan: đặt câu hỏi về SOT hiện tại

Nhìn vào SOT hiện tại, đặt câu hỏi để tìm từ khoá mới:
- **Chiều xuống:** "Luật này có Nghị định hay Thông tư nào hướng dẫn chi tiết không?"
- **Chiều ngang:** "Văn bản này đã bị sửa đổi, thay thế hay bãi bỏ chưa?"
- **Chiều thời gian:** "Phiên bản nào đang có hiệu lực tại mốc thời điểm của người dùng?"
- **Chiều rộng:** "Có vướng pháp luật chuyên ngành nào khác không?" (ví dụ: tranh chấp lao động có liên đới BHXH?)

Kết quả của bước này là từ khoá mới và nguồn tìm kiếm.

### [D] Do: tra cứu

Dùng công cụ tìm kiếm web và đọc URL của agent. Đọc `resources/search-sources.md` và `resources/cross-reference-guide.md` để tra cho đúng. Có bản gốc trên máy thì grep bản gốc trước (xem mục 8), chỉ lên web khi không có hoặc cần kiểm bản mới hơn.

**Bắt buộc trích dẫn máy móc.** Khi tìm thấy dữ liệu, agent trích xuất:
- Toạ độ: `[Cấp văn bản] [Số hiệu] - Điều X, Khoản Y, Điểm Z`
- Nguyên văn: copy chính xác câu chữ.
- Trạng thái hiệu lực tại thời điểm của người dùng.

### [C] Check: so khớp và tìm mâu thuẫn

Đặt trích dẫn mới cạnh SOT hiện tại để tìm khoảng trống hoặc mâu thuẫn:
- **Bổ sung:** làm rõ SOT thêm.
- **Xung đột:** mâu thuẫn với quy định đã có trong SOT. Áp dụng lex superior, lex posterior, lex specialis để phân xử (mục 6).
- **Dư thừa:** trích dẫn không thêm thông tin mới, hướng này đã cạn.

### [A] Act: quyết định và lưu vết IPO

1. **Chọn hướng đi:**
   - **Đào sâu:** đã tìm ra Luật, tiếp tục tìm Nghị định, Thông tư.
   - **Mở rộng:** hướng cũ cạn, chuyển sang lĩnh vực liên quan.
2. **Lưu vết IPO** bằng cách ghi nối vào `legal_phase_X.md`:
   - **I (Input):** giả thuyết của vòng này.
   - **P (Process):** công cụ đã dùng và dữ liệu gốc thu được.
   - **O (Output):** mâu thuẫn tìm thấy, quyết định cập nhật bảng SOT.
3. **Cập nhật bảng SOT** trong bộ nhớ để in ra ở bước 2.
4. Quay lại [P] nếu chưa đạt Exit Condition. Dừng khi đạt Exit Condition hoặc hai vòng liên tiếp không ra dữ liệu mới.

---

## 4. Bước 2: Đóng gói phase và xuất báo cáo tư vấn

Chỉ khi SOT đã hoàn chỉnh và thoả Exit Condition, agent mới chuyển sang tư vấn. Tư vấn dựa trên SOT chưa đủ sẽ dẫn đến kết luận sai.

### Đóng gói phase

Khi kết thúc phiên nghiên cứu, agent tổng kết vào cuối file `legal_phase_X.md`:
1. **Sự thật (Truth):** những phát hiện có SOT đối chứng, kèm nguồn.
2. **Hành động (Actionable):** giải pháp thực tế rút ra.
3. **Khoảng trống (Next Gap):** rủi ro và điểm mờ chưa rõ, làm mồi cho đợt nghiên cứu sau.

### Xuất báo cáo tư vấn

Agent không đổ toàn bộ nội dung tư vấn dài lên khung chat. Agent tạo file `legal_report_<chủ_đề>.md` trong cùng thư mục `legal_research_<chủ_đề>/`, viết đủ 5 phần dưới đây vào đó. Khung chat chỉ dùng để báo hoàn thành, tóm tắt một đoạn và trỏ link đến file báo cáo.

**Cấu trúc 5 phần bắt buộc của `legal_report_<chủ_đề>.md`:**

**(1) Tóm tắt tình huống và vấn đề pháp lý**
- Xác nhận lại 5 trục.
- Vấn đề pháp lý cốt lõi cần giải quyết.
- `[Giả định]` kèm tác động nếu có thông tin chưa xác nhận.

**(2) Căn cứ pháp lý: bảng SOT**
- Bảng SOT đầy đủ theo mẫu trong `resources/citation-format.md`.
- Sắp theo thứ bậc văn bản, ghi trạng thái hiệu lực, đánh dấu xung đột.

**(3) Phân tích phương án**
- Liệt kê từ 2 phương án xử lý trở lên nếu có.
- Mỗi phương án: căn cứ pháp lý (trỏ về số thứ tự trong SOT), ưu điểm, nhược điểm, rủi ro.
- Khi có từ 2 phương án, chấm điểm so sánh:
  - Pháp lý (1-5): căn cứ chắc đến đâu?
  - Rủi ro (1-5): khả năng bất lợi?
  - Khả thi (1-5): thực hiện được không?

**(4) Khuyến nghị đường lối và lộ trình**
- Phương án được khuyến nghị và lý do.
- Lộ trình bước tiếp theo: hồ sơ cần chuẩn bị, cơ quan thụ lý, thời hạn.
- Các mốc quan trọng cần lưu ý.

**(5) Cảnh báo và bước tiếp theo**
- Rủi ro pháp lý cần lưu ý.
- Trường hợp cần ý kiến luật sư hoặc chuyên gia.
- Nguồn tra trên web đánh dấu `[Web]` kèm URL.
- Lời nhắc: "Nội dung này mang tính tham khảo, không thay thế ý kiến pháp lý chính thức."

---

## 5. Quality Gate: 12 điểm kiểm trước khi xuất

1. Đã tạo thư mục `legal_research_...` và file `legal_phase_X.md` chưa?
2. 5 trục đã xác định đủ chưa, đặc biệt là thời điểm?
3. File phase đã có Baseline, Target, Exit Condition ở đầu chưa?
4. SOT có từ 3 trích dẫn nguyên văn trở lên chưa?
5. Mỗi trích dẫn có đủ toạ độ (văn bản - số hiệu - Điều - Khoản - Điểm) chưa?
6. Trạng thái hiệu lực đúng với mốc thời điểm của người dùng chưa?
7. Văn bản sửa đổi đã tra chéo đủ 3 chiều chưa?
8. File phase đã lưu vết IPO cho mỗi vòng PDCA chưa?
9. Đã tổng kết Truth, Actionable, Gap ở cuối file phase chưa?
10. Đã tạo file `legal_report_<chủ_đề>.md` đủ 5 phần chưa?
11. Các phương án đã được chấm điểm so sánh trong báo cáo chưa?
12. Khung chat chỉ chứa tóm tắt và link đến file báo cáo chưa?

---

## 6. Khung pháp luật Việt Nam (tham chiếu nhanh)

Đọc `resources/legal-system.md` khi cần chi tiết. Tóm tắt:

### Thứ bậc văn bản quy phạm pháp luật (Luật Ban hành VBQPPL 2025)

```
1. Hiến pháp
2. Bộ luật, Luật, Nghị quyết (Quốc hội)
3. Pháp lệnh, Nghị quyết (UBTVQH); Nghị quyết liên tịch UBTVQH - MTTQ
4. Lệnh, Quyết định (Chủ tịch nước)
5. Nghị định, Nghị quyết (Chính phủ); Nghị quyết liên tịch CP - MTTQ
6. Quyết định (Thủ tướng)
7. Nghị quyết (Hội đồng Thẩm phán TANDTC)
8. Thông tư (Bộ trưởng, Chánh án TANDTC, Viện trưởng VKSNDTC, Tổng KTNN)
9. Thông tư liên tịch
10-15. Văn bản địa phương (HĐND, UBND cấp tỉnh → huyện → xã)
```

### Xử lý xung đột

| Quy tắc | Áp dụng khi |
|---|---|
| **Lex superior** | Văn bản cấp cao thắng văn bản cấp thấp |
| **Lex posterior** | Văn bản mới thắng văn bản cũ (cùng cấp) |
| **Lex specialis** | Văn bản chuyên ngành thắng văn bản chung (cùng cấp, cùng thời điểm) |

---

## 7. Danh mục module lĩnh vực và từ khoá

**Bước bắt buộc trước mọi module:** đọc `resources/van-ban-hien-hanh.md`. Đây là bảng số hiệu văn bản đang hiệu lực của **riêng bạn**, kèm bảng "Đừng viện dẫn" các văn bản đã hết hiệu lực. Repo chỉ có mẫu rỗng `van-ban-hien-hanh.example.md`; lần đầu chép thành `van-ban-hien-hanh.md` (script `do-van-ban-moi.py` tự chép nếu chưa có). File thật nằm trong `.gitignore` nên `git pull` không đụng tới, bạn tự điền dần sau mỗi lần tra. Luật hạn dùng: dòng nào có "Kiểm lần cuối" quá **90 ngày** thì phải tra lại chiều ngang trước khi dùng làm căn cứ. Thấy dòng nào trong bảng hay trong module đã cũ thì sửa ngay tệp đó và đổi ngày kiểm.

Các file trong `resources/domains/` là bản đồ quy trình theo lĩnh vực, có ghi mốc "Baseline" và ngày đối soát số hiệu. Chúng là ảnh chụp tại thời điểm viết: agent dùng để lấy khung xương sống Luật - Nghị định - Thông tư, rồi vẫn phải tra chiều ngang để xác nhận số hiệu còn đúng.

| Nhóm lĩnh vực | File module cần đọc | Từ khoá nhận diện |
|---|---|---|
| Dân sự và gia đình | `resources/domains/01-dan-su.md` | hợp đồng, vay mượn, bồi thường, thừa kế, di chúc, ly hôn, tài sản chung, cấp dưỡng, chia tài sản, án phí |
| Hình sự và hành chính | `resources/domains/02-hinh-su-hanh-chinh.md` | tội phạm, khởi tố, án treo, tham nhũng, phạt vi phạm, khiếu nại, tố cáo, giấy phép, phạt giao thông, căn cước |
| Doanh nghiệp và lao động | `resources/domains/03-doanh-nghiep-lao-dong.md` | thành lập công ty, cổ đông, vốn, phá sản, đầu tư, sa thải, lương, BHXH, hợp đồng lao động, kỷ luật |
| Đất đai và xây dựng | `resources/domains/04-dat-dai-xay-dung.md` | sổ đỏ, đền bù, chuyển nhượng, tiền sử dụng đất, giá đất, giấy phép xây dựng, chung cư, nhà ở xã hội, dự án bất động sản |
| Thuế và tài chính | `resources/domains/05-thue-tai-chinh.md` | khai thuế, hoàn thuế, truy thu, TNCN, TNDN, GTGT, hoá đơn, đấu thầu, nhà thầu |
| Kế toán, hoá đơn, doanh nghiệp siêu nhỏ | `resources/van-ban-hien-hanh.md` (bảng của bạn) | chế độ kế toán, sổ sách, chứng từ, lưu trữ, tài sản cố định, khấu hao, hoá đơn sai sót, hộ kinh doanh, miễn thuế DNNVV |
| Chuyên ngành khác | `resources/domains/06-chuyen-nganh-khac.md` | an ninh mạng, dữ liệu, AI, chữ ký số, nhãn hiệu, bản quyền, ĐTM, ô nhiễm, giấy phép lái xe, điện lực, năng lượng |

---

## 8. Bản đồ resources và tools

Đường dẫn `<vault>` dưới đây là thư mục gốc vault của bạn; đổi theo cách bạn tổ chức.

| File | Nội dung | Dùng khi nào |
|---|---|---|
| `resources/legal-system.md` | Thứ bậc, hiệu lực, xung đột, quan hệ giữa các văn bản | Mục 2 (phân loại) và mục 4 (xung đột trong SOT) |
| `resources/cross-reference-guide.md` | Tra chéo 3 chiều: xuống, ngang, thời gian | Mục 3 (tra cứu) |
| `resources/citation-format.md` | Chuẩn trích dẫn và mẫu bảng SOT | Mục 3 (trích dẫn) và mục 4 (ghép SOT) |
| `resources/search-sources.md` | Nguồn tin cậy và cú pháp tìm kiếm | Mục 3 (tra cứu) |
| `resources/van-ban-hien-hanh.md` | Bảng văn bản đang hiệu lực của bạn, bảng "Đừng viện dẫn", mốc sắp tới, mục "Chờ xác minh" | Mục 2 bước 3, trước khi mở module domain |
| `<vault>/07_brain_kinh_doanh/Văn bản gốc/` (đổi theo vault của bạn) | Kho bản gốc tải từ datafiles.chinhphu.vn đã chuyển chữ hoặc OCR; `README.md` là mục lục | Cần trích nguyên văn: `grep -rn "Điều 50" "<kho>/253-2026-NĐ-CP.md"` trước khi lên web |
| `tools/tai-van-ban.py` | Tải một PDF ký số và chuyển chữ hoặc OCR vào kho bản gốc | Gặp văn bản dùng nhiều mà kho chưa có |
| `tools/muc-luc-van-ban-goc.py` | Dựng lại `README.md` (mục lục) của kho bản gốc | Sau khi thêm văn bản vào kho |
| `tools/vanban_cp.py` | Tìm văn bản trên vanban.chinhphu.vn theo số hiệu | Cần link PDF gốc: `python3 -c "import vanban_cp as v; print(v.tim('254/2026/NĐ-CP'))"` (chạy trong `tools/`) |
| `tools/do-van-ban-moi.py` | Dò văn bản mới trên vanban.chinhphu.vn, in ra stdout và đưa vào mục "Chờ xác minh" | Chạy tay hoặc đặt cron theo lịch của bạn; khi người dùng nói "xác minh văn bản mới" thì xử lý từng dòng mục 8 |

### Cài đặt tools

- Các script đọc biến môi trường `VAULT_VAN_BAN_GOC` để biết kho bản gốc ở đâu; mặc định là `./Văn bản gốc` (tương đối với thư mục đang đứng). Ví dụ: `export VAULT_VAN_BAN_GOC="$HOME/vault/07_brain_kinh_doanh/Văn bản gốc"`.
- `tai-van-ban.py` cần `pip install pypdf`; PDF scan cần thêm `tesseract` và gói ngôn ngữ `vie` (đặt `TESSDATA_PREFIX` nếu tessdata không ở chỗ mặc định).
- `do-van-ban-moi.py` và `vanban_cp.py` chỉ dùng thư viện chuẩn của Python, không cần token hay tài khoản nào.

### Mục "Chờ xác minh"

`do-van-ban-moi.py` không tự sửa kết luận nào. Văn bản mới khớp từ khoá hoặc nhắc tới số hiệu có trong bảng của bạn chỉ được đưa vào mục 8 "Chờ xác minh" của `van-ban-hien-hanh.md`. Khi có thời gian, bạn hoặc agent mở bản gốc, đúng thì chuyển vào các mục 1-6 (sửa dòng cũ, thêm vào bảng "Đừng viện dẫn" nếu có văn bản bị thay), rồi xoá khỏi mục 8. Không liên quan thì xoá.

---

## 9. Nguyên tắc vận hành

- Mọi kết luận kèm toạ độ pháp lý trỏ về SOT.
- Thiếu dữ kiện thì đánh dấu `[Giả định]` kèm tác động, hoặc hỏi người dùng.
- Nguồn tra web đánh dấu `[Web]` kèm URL.
- Ngày tháng viết dạng DD/MM/YYYY.
- Không tự bịa nội dung văn bản; phải copy nguyên văn từ nguồn.
- Chỉ dùng dấu gạch ngắn `-`, không dùng gạch dài.
- Skill hỗ trợ nghiên cứu và tư vấn sơ bộ, **không thay thế ý kiến pháp lý chính thức** từ luật sư hoặc cơ quan có thẩm quyền.
