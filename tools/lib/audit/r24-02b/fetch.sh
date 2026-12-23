# fetch.sh DIR: MLB 2024-26 from the release audit-cache-v2 into DIR, hashes checked
mkdir -p "$1"; cd "$1"
gh api repos/merrill3/baseball3/releases --jq '.[] | select(.tag_name=="audit-cache-v2") | .assets[] | select(.name|test("^pitches-202[456]|^manifest.json$")) | "\(.id) \(.name) \(.digest)"' > list.txt
while read id name dig; do
  gh api -H 'Accept: application/octet-stream' repos/merrill3/baseball3/releases/assets/$id > "$name" &
  if (( $(jobs -r | wc -l) >= 4 )); then wait -n; fi
done < list.txt
wait
while read id name dig; do [ "sha256:$(sha256sum "$name" | cut -d' ' -f1)" = "$dig" ] || echo BAD $name; done < list.txt
wc -l list.txt; du -sh .
