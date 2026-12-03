#!/bin/sh
# usage: sh mkmains.sh exts.txt KDP_ID
mkdir -p mains
while read -r e; do
  e=$(printf '%s' "$e" | tr -d '\r.' | tr 'A-Z' 'a-z')
  [ -z "$e" ] && continue
  printf 'main\nowner: Kai Ketelhut\nkdp-id: %s\nformat: %s\n' "$2" "$e" > "mains/main.$e"
done < "$1"
echo "done: $(ls mains | wc -l) files"
