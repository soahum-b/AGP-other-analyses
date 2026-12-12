#!/usr/bin/env bash
# Mirror the American Gut Project VioScreen (food-frequency questionnaire) folder from the
# public microbio.me FTP server and record provenance.
#
# Everything under raw-vioscreen/ is copied (about 850 MB; the two *.tsv.gz dumps are most of
# it), including the subfolders 2021.6_dp5_paper/ and Nov2022/ and AGP's own partitioning
# notebooks. Files land next to this script, wherever it is run from. Re-running only fetches
# files that are new or changed on the server (wget -N) and resumes interrupted downloads (-c).
#
# Outputs, next to the data:  checksums.sha256   sha256 of every mirrored file
#                             provenance.md      date, tool, command, per-file size/rows/timestamp/sha256
# Usage: bash main.sh
set -euo pipefail

cd "$(dirname "$0")"

BASE_URL="ftp://ftp.microbio.me/AmericanGut/raw-vioscreen/"
OWN_FILES=(main.sh checksums.sha256 provenance.md)     # written by this script, not mirrored

fetched_utc=$(date -u +%Y-%m-%dT%H:%M:%S+00:00)

echo "Mirroring $BASE_URL ..."
# -r -np        recurse, never above raw-vioscreen/
# -nH --cut-dirs=2   drop host and AmericanGut/raw-vioscreen/ so files land here
# -N            only download if newer than the local copy (keeps server timestamps)
# -c            resume partial downloads
# -t 3 --retry-connrefused   retry transient failures
# -nv           one line per file instead of progress bars
wget -r -np -nH --cut-dirs=2 -N -c -t 3 --retry-connrefused -nv "$BASE_URL"

# Every mirrored file (not the three this script writes), sorted for a stable checksum file.
mapfile -t FILES < <(find . -type f \
    ! -name "${OWN_FILES[0]}" ! -name "${OWN_FILES[1]}" ! -name "${OWN_FILES[2]}" \
    | sed 's|^\./||' | sort)

if [[ ${#FILES[@]} -eq 0 ]]; then
    echo "ERROR: nothing was downloaded" >&2
    exit 1
fi

sha256sum "${FILES[@]}" > checksums.sha256

{
    echo "# Provenance - $(basename "$PWD")"
    echo
    echo "- fetched (UTC): $fetched_utc"
    echo "- source: \`$BASE_URL\` (entire folder mirrored)"
    echo "- tool: $(wget --version | awk 'NR==1 {print $1 " " $2 ", version " $3}')"
    echo "- command: \`bash main.sh\`"
    echo "- files: ${#FILES[@]}; checksums in checksums.sha256"
    echo
    echo "| file | rows | size | server timestamp | sha256 |"
    echo "|---|---|---|---|---|"
    for f in "${FILES[@]}"; do
        case "$f" in
            *.tsv|*.ids)  rows=$(( $(wc -l < "$f") - 1 )) ;;   # minus the header line
            *)            rows="-" ;;                          # gz dumps, notebooks, subfolder files
        esac
        size=$(numfmt --to=si --format='%.1f' --suffix=B "$(stat -c %s "$f")")
        server_time=$(date -u -r "$f" +%Y-%m-%dT%H:%M:%S+00:00)
        sha=$(sha256sum "$f" | awk '{print $1}')
        echo "| $f | $rows | $size | $server_time | \`${sha:0:16}...\` |"
    done
} > provenance.md

echo
cat provenance.md
