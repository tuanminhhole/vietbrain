#!/usr/bin/env bash
# Tạo file luật toàn máy cho từng AI, trỏ về CONTEXT.md của bộ não.
# Chỉ tạo file chưa có, không ghi đè file bạn đang dùng.
set -euo pipefail

BO_NAO="$(cd "$(dirname "$0")" && pwd)"
CONTEXT="$BO_NAO/CONTEXT.md"

tao() {  # tao <đường dẫn> <nội dung>
  local f="$1"
  if [ -e "$f" ]; then
    echo "  bỏ qua (đã có): $f"
    echo "     -> tự mở file đó và thêm một dòng: Đầu mỗi phiên, đọc toàn bộ $CONTEXT và làm theo luật trong đó."
    echo "        (riêng ~/.claude/CLAUDE.md thêm dòng: @$CONTEXT)"
    return
  fi
  mkdir -p "$(dirname "$f")"
  printf '%s\n' "$2" > "$f"
  echo "  đã tạo: $f"
}

echo "Bộ não: $BO_NAO"

# Claude Code: hỗ trợ @import nên nạp thẳng CONTEXT.md
tao "$HOME/.claude/CLAUDE.md" "@$CONTEXT"

# Codex: đọc ~/.codex/AGENTS.md
tao "$HOME/.codex/AGENTS.md" "Đầu mỗi phiên, đọc toàn bộ $CONTEXT và làm theo luật trong đó. Trong repo thì đọc thêm AGENTS.md và khối \"Đang dở\" trong TASKS.md."

# Gemini CLI (và Antigravity nếu bản bạn dùng đọc file này): ~/.gemini/GEMINI.md
tao "$HOME/.gemini/GEMINI.md" "Đầu mỗi phiên, đọc toàn bộ $CONTEXT và làm theo luật trong đó. Trong repo thì đọc thêm AGENTS.md và khối \"Đang dở\" trong TASKS.md."

echo "Xong. Kiểm tra trong Claude Code bằng lệnh /context (mục Memory files)."
