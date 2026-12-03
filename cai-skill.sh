#!/usr/bin/env bash
# Cài skill bên thứ ba vào .agents/skills/ (không chép vào repo vì nặng và có giấy phép riêng).
# Dùng: ./cai-skill.sh [tên-skill]   (không có tham số thì cài tất cả trong danh sách)
set -euo pipefail

BO_NAO="$(cd "$(dirname "$0")" && pwd)"
DICH="$BO_NAO/.agents/skills"
TAM="$(mktemp -d)"
trap 'rm -rf "$TAM"' EXIT

# tên-thư-mục-đích|repo GitHub|đường dẫn trong repo
DANH_SACH="
design-taste-frontend|Leonxlnx/taste-skill|skills/taste-skill
impeccable|pbakaus/impeccable|plugin/skills/impeccable
"

cai() {  # cai <tên> <repo> <đường dẫn>
  local ten="$1" repo="$2" duong="$3"
  if [ -e "$DICH/$ten" ]; then
    echo "  bỏ qua (đã có): $DICH/$ten"
    return
  fi
  echo "  tải $repo ($duong) ..."
  git clone --quiet --depth 1 "https://github.com/$repo" "$TAM/$ten"
  mkdir -p "$DICH"
  cp -R "$TAM/$ten/$duong" "$DICH/$ten"
  local sha; sha="$(git -C "$TAM/$ten" rev-parse --short HEAD)"
  printf 'nguon: github.com/%s %s @ %s, cai %s\n' "$repo" "$duong" "$sha" "$(date +%d/%m/%Y)" > "$DICH/$ten/.nguon"
  [ -f "$TAM/$ten/LICENSE" ] && cp "$TAM/$ten/LICENSE" "$DICH/$ten/LICENSE"
  echo "  đã cài: $DICH/$ten"
}

CHON="${1:-}"
echo "$DANH_SACH" | while IFS='|' read -r ten repo duong; do
  [ -z "$ten" ] && continue
  if [ -z "$CHON" ] || [ "$CHON" = "$ten" ]; then
    cai "$ten" "$repo" "$duong"
  fi
done
echo "Xong. Skill bên thứ ba nằm trong .gitignore, chạy lại script này trên máy mới."
