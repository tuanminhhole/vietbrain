<div align="center">

<img src="assets/banner.svg" alt="vietbrain: bộ não chung cho Claude Code, Codex, Antigravity" width="100%">

# vietbrain

### Claude Code hết quota giữa chừng? Mở Codex, nó vẫn biết bạn đang làm tới đâu.

*vietbrain là bộ não chung cho Claude Code, Codex, Antigravity: một bộ bối cảnh, một bộ luật, một chỗ bàn giao. Toàn bộ là file Markdown trong một thư mục bạn tự giữ.*

<p align="center">
  <a href="https://github.com/tuanminhhole/vietbrain/releases"><img src="https://img.shields.io/badge/release-v2.0.0-A8C5B5?style=flat-square&labelColor=2B3A55" alt="Release v2.0.0" /></a>
  <a href="https://github.com/tuanminhhole/vietbrain?tab=MIT-1-ov-file"><img src="https://img.shields.io/badge/license-MIT-F3C9A6?style=flat-square&labelColor=2B3A55" alt="MIT License" /></a>
  <a href="https://github.com/tuanminhhole/vietbrain/stargazers"><img src="https://img.shields.io/github/stars/tuanminhhole/vietbrain?style=flat-square&color=F2DCA0&labelColor=2B3A55&logo=github&logoColor=F4ECD8" alt="GitHub Stars" /></a>
</p>

![Tiếng Việt](https://flagcdn.com/20x15/vn.png) **Tiếng Việt** · [![English](https://flagcdn.com/20x15/gb.png) English](README.en.md)

<img src="assets/demo.gif" alt="Demo: Claude Code trả lời từ TASKS.md, rồi Codex làm tiếp đúng việc đó" width="100%">

<sub>Demo dựng bằng kịch bản terminal. Dự án và câu trả lời là dữ liệu giả lập, file và luồng bàn giao là thật.</sub>

> Mã nguồn mở, miễn phí. Không cài plugin, không chạy dịch vụ nền. Tất cả là file Markdown bạn tự đọc, tự sửa, để trong git, mở bằng Obsidian hay editor nào cũng được.

</div>

---

## Có gì mới ở v2

- Đổi hướng từ bản v1 (vault Obsidian cho một bot AI chạy nền) sang **bộ não dùng chung cho các AI code**: Claude Code, Codex, Antigravity, Gemini CLI, Cursor.
- `CONTEXT.md` nạp mọi phiên, `AGENTS.md` là luật chung, `CLAUDE.md` và `GEMINI.md` chỉ trỏ về.
- Hộp thư bàn giao giữa các AI và khối "Đang dở" trong `TASKS.md` của từng repo.
- Ba skill dùng chung lấy từ bộ đang chạy thật: viết bài, tra cứu pháp luật, tạo PDF theo nhận diện.
- Script cài đặt, script cài skill bên thứ ba, script đo token.

---

## Vì sao cần

Mỗi AI có "memory" riêng: cuốn sổ nó tự ghi vài dòng về bạn, nó giữ, mỗi con một cuốn, không mang qua con khác được. Đổi AI là phải kể lại từ đầu: dự án gì, chạy ở đâu, đang làm tới đâu.

vietbrain đặt trí nhớ **ra ngoài AI**: một thư mục trên máy bạn, bạn tự giữ và tự sửa. AI nào trỏ vào cũng hiểu toàn cảnh ngay, không cần bạn giải thích lại. Luật và skill nằm sẵn trong đó, nên mỗi phiên nạp ít token hơn và bạn không phải nhớ mình đang có gì.

## Ý tưởng chính

1. **Luật nằm trong file, không nằm trong trí nhớ của AI.** AI nén context hay mở phiên mới thì vẫn đọc lại file.
2. **Một nguồn sự thật.** Bối cảnh chỉ viết ở `CONTEXT.md`, luật vận hành chỉ viết ở `AGENTS.md`. `CLAUDE.md`, `GEMINI.md` chỉ trỏ về, không chép.
3. **Nạp ít, tra khi cần.** Mỗi phiên chỉ nạp `CONTEXT.md`, `AGENTS.md` và mục lục. Ghi chú chi tiết chỉ mở khi việc cần.
4. **Hai lớp: thô và đã lọc.** Dữ liệu thô đổ vào hộp thư mỗi ngày, định kỳ cho AI đọc lại, bỏ rác, gộp trùng, cái còn giá trị mới thành ghi chú trong phòng tương ứng.
5. **Bàn giao nằm trên đĩa.** Việc đang dở ghi vào `TASKS.md` của repo, thư giữa các AI ghi vào `00_Hộp_thư_đến/Bàn giao/`.

---

## Bắt đầu nhanh

### Cách 1. Nhờ AI setup (khuyên dùng)

```bash
git clone https://github.com/tuanminhhole/vietbrain ~/vietbrain
cd ~/vietbrain
```

Mở Claude Code, Codex hay Antigravity ngay trong thư mục đó và nói:

> Setup bộ não này cho tôi, dự án của tôi nằm ở `<thư mục>`.

AI đọc `AGENTS.md` mục "setup", hỏi bạn vài câu để điền `CONTEXT.md`, quét từng dự án để tạo ghi chú, chép file mẫu vào từng repo và báo số token mỗi phiên sẽ nạp. Nó không commit và không sửa file ngoài thư mục khi bạn chưa đồng ý.

### Cách 2. Làm tay

```bash
git clone https://github.com/tuanminhhole/vietbrain ~/vietbrain
cd ~/vietbrain && ./cai-dat.sh
```

1. `cai-dat.sh` tạo file luật toàn máy cho từng AI (`~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, `~/.gemini/GEMINI.md`), chỉ tạo file chưa có, không ghi đè. File nào đã có thì script in ra dòng bạn cần tự thêm.
2. Sửa `CONTEXT.md` theo bạn và dự án của bạn.
3. Chép 4 file trong `mau-repo/` vào gốc mỗi repo code, sửa phần riêng.
4. Trong Claude Code gõ `/context`, xem mục "Memory files" để biết mỗi phiên tốn bao nhiêu token cho bối cảnh.

### Cập nhật bản mới

```bash
cd ~/vietbrain && git pull
```

Ghi chú của bạn nằm trong các phòng `brain_*`, không bị đụng. `CONTEXT.md` là của bạn nên có thể báo conflict khi kéo: giữ bản của bạn. Chỉ `AGENTS.md`, script và skill thay đổi theo bản mới; đọc `CHANGELOG.md` trước khi kéo.

---

## Yêu cầu

- Ít nhất một AI code: [Claude Code](https://docs.anthropic.com/en/docs/claude-code), [Codex CLI](https://github.com/openai/codex), [Antigravity](https://antigravity.google) hoặc Gemini CLI, Cursor.
- `git`. Obsidian không bắt buộc.
- Skill `tao-pdf-nhan-dien` cần thêm Python 3 và Chrome; skill thiết kế web cần Node 22.

---

## Hướng dẫn từng bước

### 1. Điền bối cảnh

`CONTEXT.md` có năm mục: bạn là ai và cách bạn muốn AI làm việc, danh sách dự án, hạ tầng, luật cứng, tra thêm ở đâu. Giữ file dưới khoảng 3.000 token vì nó nạp vào mọi phiên của mọi dự án. Trạng thái và lịch sử để ở ghi chú riêng, không nhét vào đây.

### 2. Nối từng repo code

Chép `mau-repo/{CLAUDE,AGENTS,GEMINI,TASKS}.md` vào gốc repo. `AGENTS.md` ghi lệnh chạy, lệnh test, nhánh. `TASKS.md` có khối "Đang dở" là chỗ bàn giao. `CLAUDE.md` và `GEMINI.md` chỉ trỏ về `AGENTS.md`.

### 3. Đổi AI khi hết quota

1. AI đang làm cập nhật khối "Đang dở" trong `TASKS.md`: nhánh, commit, đã làm gì, bước tiếp theo, lệnh test, quyết định đã chốt.
2. Mở AI khác trong cùng repo, nói: "đọc khối Đang dở trong TASKS.md rồi làm tiếp".
3. AI mới tự đọc `CONTEXT.md`, `AGENTS.md` và khối đó, rồi làm tiếp. Không đoán, không làm lại từ đầu.

### 4. Nuôi bộ não mỗi ngày

- Link hay, ghi chú vội, bài học vừa rút ra: ném vào `00_Hộp_thư_đến/`, không cần sắp xếp.
- Định kỳ nói với AI: "dọn hộp thư". Nó đọc, lọc, viết thành ghi chú ngắn vào đúng phòng, thêm một dòng mục lục, liệt kê cái trùng và cái cũ để bạn duyệt. Nó không tự xoá.
- Bị bạn sửa hay gặp lỗi thì AI ghi một bài học vào `09_brain_bài_học/`. Bài học áp cho mọi dự án và bạn đã duyệt mới đưa lên `CONTEXT.md` thành một dòng luật.

### 5. Giữ bộ não gọn

- Chạy `./do-kich-thuoc.sh` mỗi tuần để biết phần nạp mọi phiên đang nặng bao nhiêu.
- Chỉ đưa vào thứ nói về bạn, dự án, công ty và cách bạn muốn AI làm việc. Đọc gì hay cũng ném vào thì AI nạp nặng, tốn quota mà hiểu bạn chưa chắc hơn.
- Không đưa vào vault: mật khẩu, API key, token, khoá SSH, dữ liệu cá nhân của khách.

---

## Cấu trúc

| Đường dẫn | Chứa gì |
|---|---|
| `CONTEXT.md` | Bối cảnh gốc, nạp vào mọi phiên. Giữ dưới khoảng 3.000 token |
| `AGENTS.md` | Luật vận hành vault cho mọi AI, có mục "setup" |
| `CLAUDE.md`, `GEMINI.md` | Chỉ trỏ về `AGENTS.md` |
| `00_Hộp_thư_đến/` | Tài liệu thô mới nạp. Bên trong có `Bàn giao/` (thư giữa các AI) và `Ghi chú phiên/` (tóm tắt cuối phiên) |
| `01_brain_dự_án/` | Mỗi dự án một ghi chú |
| `02_brain_content/` đến `10_brain_marketing/` | Các phòng tri thức: content, công nghệ, mã nguồn mở, tài chính, bất động sản, kinh doanh, phát triển bản thân, marketing |
| `09_brain_bài_học/` | Bài học đã thành luật, có mục lục |
| `50_Bản_đồ/Trang chủ.md` | Điểm bắt đầu để tìm |
| `60_Nhật_ký/`, `90_Lưu_trữ/` | Nhật ký hằng ngày (Obsidian daily note), dự án và ghi chú đã xong |
| `99_Hệ_thống/` | Hiến pháp vault, mẫu ghi chú, quy trình dọn vault |
| `.agents/skills/` | Skill dùng chung, `.claude/skills` trỏ vào đây |
| `mau-repo/` | Bốn file mẫu để chép vào từng repo code |
| `cai-dat.sh` | Tạo file luật toàn máy cho từng AI |
| `cai-skill.sh` | Cài skill bên thứ ba vào `.agents/skills/` |
| `do-kich-thuoc.sh` | Ước lượng token mỗi phiên phải nạp |

---

## Skill có sẵn

Skill nằm ở `.agents/skills/`, mọi AI đọc chung. Bạn chỉ nhắc đúng từ khoá là AI tự mở skill, không cần nhớ mình có gì. Bảng đầy đủ ở [`.agents/skills/README.md`](.agents/skills/README.md).

| Skill | Làm gì | Nguồn |
|---|---|---|
| `viet-bai` | Viết bài đăng theo giọng của bạn | repo này |
| `tra-cuu-phap-luat` | Tra cứu pháp luật Việt Nam, trích nguyên văn có toạ độ Điều Khoản Điểm, xử lý văn bản sửa đổi chồng chéo. Hợp với người tự lo pháp lý, kế toán cho công ty nhỏ. Không thay thế luật sư | repo này |
| `tao-pdf-nhan-dien` | Dựng hợp đồng, báo giá, phiếu thu ra PDF đúng nhận diện của bạn, có VietQR. Khai thông tin công ty vào `nhan-dien.md` một lần | repo này |
| `impeccable` | Soát và sửa giao diện cho khỏi mùi AI | [pbakaus/impeccable](https://github.com/pbakaus/impeccable), Apache 2.0, cài bằng `./cai-skill.sh` |
| `design-taste-frontend` | Thiết kế web bớt mùi AI, có bộ kiểm trong trình duyệt thật | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill), MIT, khoảng 40 MB, cài bằng `./cai-skill.sh` |

---

## <img src="assets/obsidian.svg" width="22" alt="" valign="middle"> Mở bằng Obsidian

Thư mục vietbrain tự nó là một vault Obsidian, không phải tạo gì thêm. Obsidian để bạn đọc, liên kết, xem đồ thị; AI đọc cùng những file đó qua CLI. Sửa bên nào bên kia thấy ngay.

1. Tải [Obsidian](https://obsidian.md), mở lên chọn **Open folder as vault**, trỏ vào thư mục `~/vietbrain` vừa clone.
2. Obsidian đọc cấu hình có sẵn trong `.obsidian/` (giao diện, daily note, template, danh sách plugin). Lần đầu mở sẽ hỏi có tin cậy vault không, chọn Trust.
3. Muốn trang mục lục tự liệt kê thì vào Settings, Community plugins, cài và bật Dataview. Repo chỉ khai tên plugin, không kèm file plugin.
4. Daily note dùng mẫu trong `99_Hệ_thống/`, ghi vào `60_Nhật_ký/`. Ghi chú mới tạo trong Obsidian cũng nằm trong vault, AI đọc được bình thường.

Không dùng Obsidian cũng không sao: mở bằng VS Code hay editor nào cũng được, chỉ mất đồ thị liên kết và mục lục tự động.

---

## Câu hỏi thường gặp

<details>
<summary><b>Khác gì memory của Claude hay ChatGPT?</b></summary>

Memory là sổ AI tự ghi, nó quyết định ghi gì, mỗi AI một cuốn. vietbrain là thư mục bạn giữ, bạn sửa, AI nào cũng đọc được. Hai thứ không thay nhau: làm việc trên vietbrain thì memory của AI cũng tự khớp theo.

</details>

<details>
<summary><b>Phải dùng Obsidian không?</b></summary>

Không. Mở bằng VS Code hay editor nào cũng được. Obsidian chỉ thêm đồ thị liên kết và mục lục Dataview cho người xem, xem mục "Mở bằng Obsidian" ở trên. AI không chạy Dataview nên `AGENTS.md` dặn AI thêm dòng mục lục bằng tay.

</details>

<details>
<summary><b>Có đưa code vào vault không?</b></summary>

Không. Vault chỉ giữ ghi chú về dự án. Code ở repo của nó, repo có `AGENTS.md` và `TASKS.md` riêng trỏ về vault.

</details>

<details>
<summary><b>Antigravity không đọc `CLAUDE.md` thì sao?</b></summary>

Đúng, Antigravity và Codex đọc `AGENTS.md`, không đọc `CLAUDE.md`. Vì vậy luật chỉ viết ở `AGENTS.md`, còn `CLAUDE.md` chỉ có một dòng `@AGENTS.md`.

</details>

<details>
<summary><b>Dùng trên Windows được không?</b></summary>

Được. Chỉ có `.claude/skills` là liên kết tượng trưng (symlink) trỏ vào `.agents/skills`; Windows chưa bật symlink thì git tạo ra một file chữ thay vì liên kết. Khi đó xoá file đó đi và chạy `mklink /D .claude\skills ..\.agents\skills` trong cmd quyền admin, hoặc bật Developer Mode rồi clone lại.

</details>

<details>
<summary><b>Dùng bản CLI hay bản Desktop?</b></summary>

Cùng một bộ não dùng được cả hai. Riêng Claude Code, bản CLI nạp ít token hơn bản Desktop trong cùng thư mục, nên khi quota sắp hết thì mở CLI.

</details>

---

## Học từ đâu

- [AGENTS.md](https://agents.md): chuẩn mở cho file hướng dẫn AI code, được Codex, Cursor, Gemini CLI đọc.
- [LLM Wiki của Andrej Karpathy](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f): tài liệu thô để nguyên, AI viết và giữ wiki. Ba việc: nạp, hỏi, dọn.
- [Cline Memory Bank](https://docs.cline.bot/features/memory-bank): ghi "đang làm gì" và "tiến độ" ra file để phiên sau làm tiếp.
- [obsidian-second-brain](https://github.com/eugeniughelbur/obsidian-second-brain): sổ ghi chung để nhiều AI biết AI khác đã làm gì.

---

## Ghi công

- [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) và [pbakaus/impeccable](https://github.com/pbakaus/impeccable): hai skill thiết kế cài qua `cai-skill.sh`.
- Logo Obsidian, Claude Code và OpenAI lấy từ [thesvg.org](https://thesvg.org) (MIT), logo Antigravity là biểu tượng chính thức của [antigravity.google](https://antigravity.google). Logo thuộc về chủ sở hữu tương ứng.
- [Kanit](https://fonts.google.com/specimen/Kanit) (SIL OFL): font có đủ dấu tiếng Việt dùng trong skill tạo PDF.
- [Obsidian](https://obsidian.md) và cộng đồng PKM Việt Nam đã góp ý cho bản v1.

---

## Tác giả và đóng góp

Làm bởi **[tuanminhhole (Kent)](https://github.com/tuanminhhole)**, người sáng lập [MonkeyTech](https://monkeytech.vn), từ bộ não đang dùng thật để điều hành công ty cùng nhiều AI. Bản chia sẻ đã gọt hết thông tin riêng, chỉ giữ khung và luật.

Góp ý và PR đều được hoan nghênh. Thấy hữu ích thì cho repo một ngôi sao để nhiều người tìm thấy hơn.

---

## Hệ sinh thái MonkeyTech

Các sản phẩm cùng nhà, đều được nuôi bằng một bộ não như thế này:

<div align="center">
<table>
<tr>
<td align="center" valign="top" width="33%"><a href="https://monkeytech.vn"><img src="https://monkeytech.vn/brand/monkeytech/monkeytech-icon-128.webp?v=3" width="56" alt="MonkeyTech"><br><sub><b>MonkeyTech</b></sub></a><br><sub>AI và chuyển đổi số</sub></td>
<td align="center" valign="top" width="33%"><a href="https://agent.monkeytech.vn"><img src="https://monkeytech.vn/brand/agent/agent-icon-128.webp?v=3" width="56" alt="MonkeyAgent"><br><sub><b>MonkeyAgent</b></sub></a><br><sub>Trợ lý AI Zalo, Telegram</sub></td>
<td align="center" valign="top" width="33%"><a href="https://api.monkeytech.vn"><img src="https://monkeytech.vn/brand/api/api-icon-128.webp?v=3" width="56" alt="MonkeyAPI"><br><sub><b>MonkeyAPI</b></sub></a><br><sub>Cổng API AI</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><a href="https://pay.monkeytech.vn"><img src="https://monkeytech.vn/brand/monkeypay/monkeypay-icon-128.webp?v=3" width="56" alt="MonkeyPay"><br><sub><b>MonkeyPay</b></sub></a><br><sub>Cổng thanh toán</sub></td>
<td align="center" valign="top" width="33%"><a href="https://hrm.monkeytech.vn"><img src="https://monkeytech.vn/brand/hrm/hrm-icon-128.webp?v=3" width="56" alt="MonkeyHRM"><br><sub><b>MonkeyHRM</b></sub></a><br><sub>Chấm công, lương</sub></td>
<td align="center" valign="top" width="33%"><a href="https://pos.monkeytech.vn"><img src="https://monkeytech.vn/brand/pos/pos-icon-128.webp?v=3" width="56" alt="MonkeyPOS"><br><sub><b>MonkeyPOS</b></sub></a><br><sub>Bán hàng tại quầy</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><a href="https://salon.monkeytech.vn"><img src="https://monkeytech.vn/brand/salon/salon-icon-128.webp?v=3" width="56" alt="MonkeySalon"><br><sub><b>MonkeySalon</b></sub></a><br><sub>Salon, barber, nail</sub></td>
<td align="center" valign="top" width="33%"><a href="https://vps.monkeytech.vn"><img src="https://monkeytech.vn/brand/vps/vps-icon-128.webp?v=3" width="56" alt="MonkeyVPS"><br><sub><b>MonkeyVPS</b></sub></a><br><sub>Máy chủ ảo tại VN</sub></td>
<td align="center" valign="top" width="33%"><a href="https://connect.monkeytech.vn"><img src="https://monkeytech.vn/brand/connect/connect-icon-128.webp?v=3" width="56" alt="MonkeyConnect"><br><sub><b>MonkeyConnect</b></sub></a><br><sub>Nối Fanpage, Instagram</sub></td>
</tr>
</table>
</div>

**Repo mã nguồn mở cùng tác giả**

- [openclaw-setup](https://github.com/tuanminhhole/openclaw-setup): dựng bot AI miễn phí trên Telegram, Zalo, Messenger bằng một giao diện web.
- [openclaw-zalo-connect](https://github.com/tuanminhhole/openclaw-zalo-connect): kênh Zalo cá nhân cho bot, đăng nhập bằng QR.
- [openclaw-zalo-mod](https://github.com/tuanminhhole/openclaw-zalo-mod): quản lý nhóm Zalo không tốn token.
- [openclaw-fb-messenger](https://github.com/tuanminhhole/openclaw-fb-messenger): kênh Facebook Messenger cho bot.
- [openclaw-learning-memory](https://github.com/tuanminhhole/openclaw-learning-memory): bộ nhớ nạp vào mọi lượt cho bot.

---

<div align="center">

<a href="https://monkeytech.vn"><img src="https://monkeytech.vn/brand/monkeytech/monkeytech-icon-128.webp?v=3" width="40" alt="MonkeyTech"></a>

<sub><b>vietbrain</b> · một sản phẩm mở của <a href="https://monkeytech.vn">MonkeyTech</a> · MIT License</sub>

<sub>
<a href="https://zalo.me/0374692680">Zalo</a> ·
<a href="https://www.facebook.com/monkeytech.vn">Facebook</a> ·
<a href="https://t.me/monkeytech_vn">Telegram</a> ·
<a href="https://www.youtube.com/@monkeytech-vn">YouTube</a> ·
<a href="https://www.tiktok.com/@monkeytech.vn">TikTok</a> ·
<a href="https://github.com/tuanminhhole">GitHub</a>
</sub>

<sub>Công ty TNHH Giải pháp Công nghệ MonkeyTech · info@monkeytech.vn · 0374 692 680</sub>

</div>
