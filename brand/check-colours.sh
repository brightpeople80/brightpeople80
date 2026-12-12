#!/bin/sh
# Flags any hex colour in a file that is not a locked brand colour (or black/white/greys/shadows).
# Usage: sh brand/check-colours.sh path/to/file.html
grep -oiE '#[0-9a-f]{6}\b' "$1" | tr 'a-f' 'A-F' | sort -u | grep -vE '^#(0A223C|FDC202|F4EDDC|B8902A|FFFFFF|000000|FFFDF7|123257|071A2F|081A30)$' && echo "^ off-brand colours found in $1" || echo "OK: only locked brand colours in $1"
