<div align="center">

<img src="assets/banner.svg" alt="vietbrain: a shared brain for Claude Code, Codex and Antigravity" width="100%">

# vietbrain

### Hit the Claude quota mid-task? Open Codex. It still knows the project.

*vietbrain is a shared brain for Claude Code, Codex and Antigravity: one context file, one set of rules, one place to hand work over. Plain Markdown in a folder you own.*

<p align="center">
  <a href="https://github.com/tuanminhhole/vietbrain/releases"><img src="https://img.shields.io/badge/release-v2.0.0-A8C5B5?style=flat-square&labelColor=2B3A55" alt="Release v2.0.0" /></a>
  <a href="https://github.com/tuanminhhole/vietbrain?tab=MIT-1-ov-file"><img src="https://img.shields.io/badge/license-MIT-F3C9A6?style=flat-square&labelColor=2B3A55" alt="MIT License" /></a>
  <a href="https://github.com/tuanminhhole/vietbrain/stargazers"><img src="https://img.shields.io/github/stars/tuanminhhole/vietbrain?style=flat-square&color=F2DCA0&labelColor=2B3A55&logo=github&logoColor=F4ECD8" alt="GitHub Stars" /></a>
</p>

[![Tiếng Việt](https://flagcdn.com/20x15/vn.png) Tiếng Việt](README.md) · ![English](https://flagcdn.com/20x15/gb.png) **English**

<img src="assets/demo.en.gif" alt="Demo: Claude Code answers from TASKS.md, then Codex picks up the same task" width="100%">

<sub>Scripted terminal demo. The project and replies are mock data, the files and the flow are real.</sub>

> Open source, MIT. No plugin, no background service. Everything is a Markdown file you read, edit and keep in git. Open it in Obsidian or any editor.

</div>

---

## What's new in v2

- A new direction: v1 was an Obsidian vault for one AI bot. v2 is a **brain shared by coding agents**: Claude Code, Codex, Antigravity, Gemini CLI, Cursor.
- `CONTEXT.md` loads into every session. `AGENTS.md` holds the rules. `CLAUDE.md` and `GEMINI.md` only point to it.
- A hand-off inbox between agents, plus a "Work in progress" block in each repo's `TASKS.md`.
- Three shared skills taken from a setup that runs in production: long-form writing, Vietnamese legal lookup, branded PDFs.
- Install script, third-party skill installer, token size script.

---

## Why

Every agent has its own memory. It writes a few lines about you, keeps them to itself, and nothing moves to the next agent. Switch tools and you start over: what the project is, where it runs, what you were in the middle of.

vietbrain keeps memory **outside the agent**: one folder on your machine that you own and edit. Point any agent at it and it has the full picture, with no retelling. Rules and skills live in the same folder, so each session loads fewer tokens and you never have to remember what you already have.

## How it works

1. **Rules live in files, not in the agent's memory.** When context gets compacted or a new session opens, the files are still there.
2. **One source of truth.** Context lives in `CONTEXT.md` and nowhere else. Operating rules live in `AGENTS.md`. `CLAUDE.md` and `GEMINI.md` point to them instead of copying.
3. **Load little, look up on demand.** A session loads `CONTEXT.md`, `AGENTS.md` and the room indexes. Detailed notes open only when the task needs them.
4. **Two layers: raw and curated.** Raw material lands in the inbox every day. Now and then an agent reads it back, drops the noise, merges duplicates, and what is still worth keeping becomes a note in the right room.
5. **Hand-offs live on disk.** Unfinished work goes into the repo's `TASKS.md`. Messages between agents go into `00_Hộp_thư_đến/Bàn giao/`.

---

## Quick start

### Option 1. Let the agent set it up (recommended)

```bash
git clone https://github.com/tuanminhhole/vietbrain ~/vietbrain
cd ~/vietbrain
```

Open Claude Code, Codex or Antigravity inside that folder and say:

> Set up this brain for me. My projects live in `<folder>`.

The agent reads the "setup" section of `AGENTS.md`, asks you a few questions to fill in `CONTEXT.md`, scans each project to write a note for it, copies the template files into each repo, and reports how many tokens a session will load. It does not commit and does not touch files outside the folder until you say so.

### Option 2. By hand

```bash
git clone https://github.com/tuanminhhole/vietbrain ~/vietbrain
cd ~/vietbrain && ./cai-dat.sh
```

1. `cai-dat.sh` creates the machine-wide rule file for each agent (`~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, `~/.gemini/GEMINI.md`). It only creates files that do not exist yet. If one already exists, the script prints the line you need to add yourself.
2. Edit `CONTEXT.md` for you and your projects.
3. Copy the four files in `mau-repo/` into the root of each code repo and fill in the repo-specific parts.
4. In Claude Code, run `/context` and check "Memory files" to see how many tokens of context each session loads.

### Updating

```bash
cd ~/vietbrain && git pull
```

Your notes live in the `brain_*` rooms and are never touched. `CONTEXT.md` is yours, so it may conflict on pull: keep your version. Only `AGENTS.md`, the scripts and the skills change between releases. Read `CHANGELOG.md` before pulling.

---

## Requirements

- At least one coding agent: [Claude Code](https://docs.anthropic.com/en/docs/claude-code), [Codex CLI](https://github.com/openai/codex), [Antigravity](https://antigravity.google), Gemini CLI or Cursor.
- `git`. Obsidian is optional.
- The `tao-pdf-nhan-dien` skill needs Python 3 and Chrome. The web design skills need Node 22.

---

## Step by step

### 1. Fill in the context

`CONTEXT.md` has five sections: who you are and how you want agents to work, your projects, your infrastructure, hard rules, and where to look things up. Keep it under about 3,000 tokens, because it loads into every session of every project. Status and history belong in separate notes, not here.

### 2. Connect each code repo

Copy `mau-repo/{CLAUDE,AGENTS,GEMINI,TASKS}.md` into the repo root. `AGENTS.md` lists the run command, the test command and the branches. `TASKS.md` has the "Work in progress" block where hand-offs happen. `CLAUDE.md` and `GEMINI.md` only point to `AGENTS.md`.

### 3. Switch agents when you run out of quota

1. The current agent updates the "Work in progress" block in `TASKS.md`: branch, commit, what is done, next step, test command, decisions already made.
2. Open another agent in the same repo and say: "read the Work in progress block in TASKS.md and continue".
3. The new agent reads `CONTEXT.md`, `AGENTS.md` and that block, then carries on. No guessing, no starting over.

### 4. Feed the brain every day

- Good links, quick notes, a lesson you just learned: drop them in `00_Hộp_thư_đến/`. No sorting needed.
- Every so often, tell the agent: "clean the inbox". It reads, filters, writes short notes into the right room, adds one line to that room's index, and lists duplicates and stale notes for you to review. It never deletes on its own.
- When you correct the agent or it hits a bug, it writes a lesson into `09_brain_bài_học/`. A lesson that applies to every project, once you approve it, becomes one line in `CONTEXT.md`.

### 5. Keep the brain lean

- Run `./do-kich-thuoc.sh` once a week to see how heavy the always-loaded part has become.
- Only keep what is about you, your projects, your company and how you want agents to work. Dumping everything you read in there makes every session heavier and burns quota without making the agent understand you better.
- Never store passwords, API keys, tokens, SSH keys or customer data in the vault.

---

## Layout

| Path | What it holds |
|---|---|
| `CONTEXT.md` | Root context, loaded into every session. Keep under about 3,000 tokens |
| `AGENTS.md` | Operating rules for every agent, including the "setup" section |
| `CLAUDE.md`, `GEMINI.md` | Pointers to `AGENTS.md` |
| `00_Hộp_thư_đến/` | Inbox for raw material. Contains `Bàn giao/` (messages between agents) and `Ghi chú phiên/` (end-of-session summaries) |
| `01_brain_dự_án/` | One note per project |
| `02_brain_content/` to `10_brain_marketing/` | Knowledge rooms: content, tech, open source, finance, real estate, business, personal growth, marketing |
| `09_brain_bài_học/` | Lessons that became rules, with an index |
| `50_Bản_đồ/Trang chủ.md` | The starting point for finding anything |
| `60_Nhật_ký/`, `90_Lưu_trữ/` | Daily notes (Obsidian daily note) and archived projects and notes |
| `99_Hệ_thống/` | Vault constitution, note templates, cleanup routine |
| `.agents/skills/` | Shared skills. `.claude/skills` points here |
| `mau-repo/` | Four template files to copy into each code repo |
| `cai-dat.sh` | Creates the machine-wide rule file for each agent |
| `cai-skill.sh` | Installs third-party skills into `.agents/skills/` |
| `do-kich-thuoc.sh` | Estimates the tokens each session loads |

Folder and file names are in Vietnamese. Every agent reads them the same way, and you can rename them once you own the vault.

---

## Skills included

Skills live in `.agents/skills/` and every agent reads the same set. Mention the right keywords and the agent opens the skill on its own. The full table is in [`.agents/skills/README.md`](.agents/skills/README.md).

| Skill | What it does | Source |
|---|---|---|
| `viet-bai` | Writes posts in your own voice | this repo |
| `tra-cuu-phap-luat` | Looks up Vietnamese law, quotes the exact article, clause and point, and untangles overlapping amendments. Built for people who handle legal and accounting work for a small company themselves. Not a substitute for a lawyer | this repo |
| `tao-pdf-nhan-dien` | Turns contracts, quotes and receipts into branded PDFs with VietQR. Fill in your company details in `nhan-dien.md` once | this repo |
| `impeccable` | Reviews and fixes UI so it stops looking AI-made | [pbakaus/impeccable](https://github.com/pbakaus/impeccable), Apache 2.0, install with `./cai-skill.sh` |
| `design-taste-frontend` | Web design with less AI feel, with a checker that runs in a real browser | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill), MIT, about 40 MB, install with `./cai-skill.sh` |

---

## <img src="assets/obsidian.svg" width="22" alt="" valign="middle"> Open in Obsidian

The vietbrain folder is already an Obsidian vault. Obsidian gives you reading, links and the graph view. Agents read the same files through the CLI. Edit on one side and the other sees it at once.

1. Download [Obsidian](https://obsidian.md), choose **Open folder as vault**, and point it at the `~/vietbrain` folder you cloned.
2. Obsidian picks up the config in `.obsidian/` (theme, daily notes, templates, plugin list). On first open it asks whether to trust the vault. Choose Trust.
3. For auto-generated index pages, go to Settings, Community plugins, and install and enable Dataview. The repo only lists the plugin name, it does not ship plugin files.
4. Daily notes use the template in `99_Hệ_thống/` and go into `60_Nhật_ký/`. Notes you create in Obsidian live in the same vault, so agents read them like any other file.

You can skip Obsidian. VS Code or any editor works, you only lose the link graph and the auto indexes.

---

## FAQ

<details>
<summary><b>How is this different from Claude or ChatGPT memory?</b></summary>

Memory is a notebook the agent writes for itself. It decides what to keep, and each agent has its own. vietbrain is a folder you keep and edit, and every agent can read it. They do not replace each other: work on top of vietbrain and the agent's own memory falls in line.

</details>

<details>
<summary><b>Do I need Obsidian?</b></summary>

No. VS Code or any editor works. Obsidian adds the link graph and Dataview indexes for human readers, see "Open in Obsidian" above. Agents do not run Dataview, so `AGENTS.md` tells them to add index lines by hand.

</details>

<details>
<summary><b>Does code go into the vault?</b></summary>

No. The vault only holds notes about projects. Code stays in its own repo, and that repo has its own `AGENTS.md` and `TASKS.md` pointing back to the vault.

</details>

<details>
<summary><b>Antigravity does not read <code>CLAUDE.md</code>. What then?</b></summary>

Right. Antigravity and Codex read `AGENTS.md`, not `CLAUDE.md`. That is why the rules live only in `AGENTS.md`, and `CLAUDE.md` is a single line: `@AGENTS.md`.

</details>

<details>
<summary><b>Does it work on Windows?</b></summary>

Yes. The only catch is `.claude/skills`, which is a symlink to `.agents/skills`. If symlinks are off on your Windows, git creates a text file instead of a link. Delete that file and run `mklink /D .claude\skills ..\.agents\skills` in an admin cmd, or turn on Developer Mode and clone again.

</details>

<details>
<summary><b>CLI or Desktop?</b></summary>

The same brain works with both. For Claude Code specifically, the CLI loads fewer tokens than the Desktop app in the same folder, so when quota runs low, open the CLI.

</details>

<details>
<summary><b>Why are the folder names in Vietnamese?</b></summary>

The vault came out of a Vietnamese company that runs on it every day, and the shared skills are built for Vietnamese writing and law. Agents do not care what the folders are called. Rename them if you like, then update the paths in `AGENTS.md` and `CONTEXT.md`.

</details>

---

## Prior art

- [AGENTS.md](https://agents.md): the open standard for agent instruction files, read by Codex, Cursor and Gemini CLI.
- [Andrej Karpathy's LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f): raw sources stay untouched, the model writes and maintains the wiki. Three jobs: ingest, query, lint.
- [Cline Memory Bank](https://docs.cline.bot/features/memory-bank): "active context" and "progress" written to files so the next session can continue.
- [obsidian-second-brain](https://github.com/eugeniughelbur/obsidian-second-brain): a shared log so several agents know what the others have done.

---

## Credits

- [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) and [pbakaus/impeccable](https://github.com/pbakaus/impeccable): the two design skills installed by `cai-skill.sh`.
- Obsidian, Claude Code and OpenAI logos from [thesvg.org](https://thesvg.org) (MIT). The Antigravity logo is the official mark of [antigravity.google](https://antigravity.google). Logos belong to their owners.
- [Kanit](https://fonts.google.com/specimen/Kanit) (SIL OFL): a font with full Vietnamese diacritics, used by the PDF skill.
- [Obsidian](https://obsidian.md) and the Vietnamese PKM community, who gave feedback on v1.

---

## Author and contributing

Built by **[tuanminhhole (Kent)](https://github.com/tuanminhhole)**, founder of [MonkeyTech](https://monkeytech.vn), from the brain that actually runs the company alongside several agents. The public version has all private details stripped out. What is left is the structure and the rules.

Issues and pull requests are welcome. If this saves you a retelling, a star helps others find it.

---

## The MonkeyTech ecosystem

Products from the same shop, all fed by a brain like this one:

<div align="center">
<table>
<tr>
<td align="center" valign="top" width="33%"><a href="https://monkeytech.vn"><img src="https://monkeytech.vn/brand/monkeytech/monkeytech-icon-128.webp?v=3" width="56" alt="MonkeyTech"><br><sub><b>MonkeyTech</b></sub></a><br><sub>AI and digital transformation</sub></td>
<td align="center" valign="top" width="33%"><a href="https://agent.monkeytech.vn"><img src="https://monkeytech.vn/brand/agent/agent-icon-128.webp?v=3" width="56" alt="MonkeyAgent"><br><sub><b>MonkeyAgent</b></sub></a><br><sub>AI assistant on Zalo and Telegram</sub></td>
<td align="center" valign="top" width="33%"><a href="https://api.monkeytech.vn"><img src="https://monkeytech.vn/brand/api/api-icon-128.webp?v=3" width="56" alt="MonkeyAPI"><br><sub><b>MonkeyAPI</b></sub></a><br><sub>AI API gateway</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><a href="https://pay.monkeytech.vn"><img src="https://monkeytech.vn/brand/monkeypay/monkeypay-icon-128.webp?v=3" width="56" alt="MonkeyPay"><br><sub><b>MonkeyPay</b></sub></a><br><sub>Payment gateway</sub></td>
<td align="center" valign="top" width="33%"><a href="https://hrm.monkeytech.vn"><img src="https://monkeytech.vn/brand/hrm/hrm-icon-128.webp?v=3" width="56" alt="MonkeyHRM"><br><sub><b>MonkeyHRM</b></sub></a><br><sub>Attendance and payroll</sub></td>
<td align="center" valign="top" width="33%"><a href="https://pos.monkeytech.vn"><img src="https://monkeytech.vn/brand/pos/pos-icon-128.webp?v=3" width="56" alt="MonkeyPOS"><br><sub><b>MonkeyPOS</b></sub></a><br><sub>Point of sale</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><a href="https://salon.monkeytech.vn"><img src="https://monkeytech.vn/brand/salon/salon-icon-128.webp?v=3" width="56" alt="MonkeySalon"><br><sub><b>MonkeySalon</b></sub></a><br><sub>Salons, barbers, nails</sub></td>
<td align="center" valign="top" width="33%"><a href="https://vps.monkeytech.vn"><img src="https://monkeytech.vn/brand/vps/vps-icon-128.webp?v=3" width="56" alt="MonkeyVPS"><br><sub><b>MonkeyVPS</b></sub></a><br><sub>VPS hosted in Vietnam</sub></td>
<td align="center" valign="top" width="33%"><a href="https://connect.monkeytech.vn"><img src="https://monkeytech.vn/brand/connect/connect-icon-128.webp?v=3" width="56" alt="MonkeyConnect"><br><sub><b>MonkeyConnect</b></sub></a><br><sub>Connects Fanpage and Instagram</sub></td>
</tr>
</table>
</div>

**Open source repos by the same author**

- [openclaw-setup](https://github.com/tuanminhhole/openclaw-setup): free AI bots on Telegram, Zalo and Messenger from one web UI.
- [openclaw-zalo-connect](https://github.com/tuanminhhole/openclaw-zalo-connect): personal Zalo channel for bots, QR login.
- [openclaw-zalo-mod](https://github.com/tuanminhhole/openclaw-zalo-mod): Zalo group management with zero tokens.
- [openclaw-fb-messenger](https://github.com/tuanminhhole/openclaw-fb-messenger): Facebook Messenger channel for bots.
- [openclaw-learning-memory](https://github.com/tuanminhhole/openclaw-learning-memory): memory loaded into every turn for bots.

---

<div align="center">

<a href="https://monkeytech.vn"><img src="https://monkeytech.vn/brand/monkeytech/monkeytech-icon-128.webp?v=3" width="40" alt="MonkeyTech"></a>

<sub><b>vietbrain</b> · an open source product by <a href="https://monkeytech.vn">MonkeyTech</a> · MIT License</sub>

<sub>
<a href="https://zalo.me/0374692680">Zalo</a> ·
<a href="https://www.facebook.com/monkeytech.vn">Facebook</a> ·
<a href="https://t.me/monkeytech_vn">Telegram</a> ·
<a href="https://www.youtube.com/@monkeytech-vn">YouTube</a> ·
<a href="https://www.tiktok.com/@monkeytech.vn">TikTok</a> ·
<a href="https://github.com/tuanminhhole">GitHub</a>
</sub>

<sub>MonkeyTech Technology Solutions Co., Ltd · info@monkeytech.vn · +84 374 692 680</sub>

</div>
