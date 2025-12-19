#!/usr/bin/env python3
# Apache bandwidth FULL report (ALL URLs -> CSV)
# Works with Apache/Nginx "combined" style logs.
# Output in MB (decimal, 1 MB = 1,000,000 bytes)

from pathlib import Path
import gzip
import csv
import re
from collections import defaultdict
from urllib.parse import urlsplit

# ===== Settings (optional) =====
INCLUDE_QUERY = False          # True करें तो ?query-string भी key में जोड़ देगा
LOG_GLOBS = [
    "access.txt", "access.log", "access.log.*",
    "*.log", "*.txt", "*.gz"
]                              # कौन-कौन सी फाइलें उठानी हैं
CSV_NAME = "apache_urls_all_mb.csv"
MB_DIVISOR = 1_000_000         # decimal MB (AWS style)
# ===============================

REQ_STATUS_BYTES_RE = re.compile(r'"\s*(\d{3})\s+(-|\d+)\s+"')

def open_maybe_gz(p: Path):
    return gzip.open(p, "rt", encoding="utf-8", errors="replace") if p.suffix == ".gz" \
           else open(p, "rt", encoding="utf-8", errors="replace")

def parse_req_path(req: str) -> str:
    # req looks like: METHOD SP URI SP HTTP/x.y
    # URI may be relative (/path?x=1) or absolute (https://host/path)
    parts = req.split()
    if len(parts) < 2:
        return "-"
    uri = parts[1]
    u = urlsplit(uri)
    path = u.path or "-"
    if INCLUDE_QUERY and u.query:
        return f"{path}?{u.query}"
    return path

def parse_files(paths):
    total_bytes = 0
    total_reqs = 0
    per_url = defaultdict(lambda: {"bytes": 0, "count": 0})

    for path in paths:
        with open_maybe_gz(path) as f:
            for line in f:
                # find the request part (first quoted string)
                q1 = line.find('"')
                if q1 == -1:
                    continue
                q2 = line.find('"', q1 + 1)
                if q2 == -1:
                    continue
                req = line[q1 + 1:q2]

                # grab status + bytes just after request
                m = REQ_STATUS_BYTES_RE.search(line[q2:])
                if not m:
                    continue
                # status = m.group(1)  # Not used right now
                bytes_field = m.group(2)
                body_bytes = int(bytes_field) if bytes_field.isdigit() else 0

                url_key = parse_req_path(req)
                if url_key == "-":
                    continue

                per_url[url_key]["bytes"] += body_bytes
                per_url[url_key]["count"] += 1
                total_bytes += body_bytes
                total_reqs += 1

    return total_bytes, total_reqs, per_url

def find_log_files(base: Path):
    files = []
    for pat in LOG_GLOBS:
        files.extend(base.glob(pat))
    return sorted(set(p for p in files if p.is_file()))

def main():
    here = Path(__file__).parent
    files = find_log_files(here)
    if not files:
        print("⚠️  कोई log फाइल नहीं मिली. इस स्क्रिप्ट को अपनी Apache access logs वाली डायरेक्टरी में रखें.")
        print("खोजे जाने वाले पैटर्न:", ", ".join(LOG_GLOBS))
        return

    print("="*72)
    print("Apache Bandwidth FULL Report (auto-detect files, ALL URLs -> CSV)")
    print("-"*72)
    for p in files:
        print("•", p.name)
    print("-"*72)

    total_bytes, total_reqs, per_url = parse_files(files)
    total_mb = total_bytes / MB_DIVISOR
    total_urls = len(per_url)

    # Summary
    print(f"Total requests              : {total_reqs}")
    print(f"Total unique URLs           : {total_urls}")
    print(f"Total egress (body bytes)   : {total_mb:.2f} MB (decimal)")

    # CSV (ALL URLs) — MB में
    items = sorted(per_url.items(), key=lambda kv: kv[1]["bytes"], reverse=True)
    csv_path = Path(__file__).with_name(CSV_NAME)
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["rank","url","requests","mb","percent_of_total"])
        for i, (url, agg) in enumerate(items, start=1):
            b = agg["bytes"]
            mb = b / MB_DIVISOR
            pct = (b/total_bytes*100.0) if total_bytes > 0 else 0.0
            w.writerow([i, url, agg["count"], f"{mb:.2f}", f"{pct:.4f}"])

    print("-"*72)
    print(f"ALL URLs CSV saved: {csv_path}")
    print("Columns: rank, url, requests, mb, percent_of_total")

if __name__ == "__main__":
    main()
