#!/usr/bin/env bash
# Ước lượng số token mỗi phiên phải nạp từ bộ não.
# Hệ số 0,5 token mỗi byte, đo trên tiếng Việt có dấu bằng lệnh /context của Claude Code.
# Muốn số chính xác: gõ /context trong Claude Code.
set -euo pipefail
BO_NAO="$(cd "$(dirname "$0")" && pwd)"

byte() { cat "$@" 2>/dev/null | wc -c | tr -d ' '; }

b=$(byte "$BO_NAO/CONTEXT.md" "$BO_NAO/AGENTS.md")
echo "Nạp mọi phiên (CONTEXT.md + AGENTS.md): $b byte, khoảng $(( b / 2 )) token"
[ $(( b / 2 )) -gt 4000 ] && echo "  -> quá 4.000 token, nên tách bớt sang 01_brain_dự_án/ hoặc 09_brain_bài_học/"

t=$(find "$BO_NAO" -name '*.md' -not -path '*/.git/*' -not -path '*/.agents/skills/design-taste-frontend/*' -not -path '*/.agents/skills/impeccable/*' -print0 | xargs -0 cat | wc -c | tr -d ' ')
echo "Toàn vault (chỉ đọc khi cần): $t byte, khoảng $(( t / 2 )) token"
