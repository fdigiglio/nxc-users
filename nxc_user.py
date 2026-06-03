#!/usr/bin/env python3
import re
import sys

ROW_RE = re.compile(r'^\s*\w+\s+\d{1,3}(?:\.\d{1,3}){3}\s+\d+\s+\S+\s+([^\s]+)\s+')

SKIP_PREFIXES = ("[*]", "[+]", "[-]")
SKIP_CONTAINS = ("-Username-", "Enumerated", "Windows", "Build", "domain users:")

def iter_lines(fp):
    for line in fp:
        line = line.rstrip("\n")
        if not line.strip():
            continue
        yield line

def main():
    fp = open(sys.argv[1], "r", encoding="utf-8", errors="ignore") if len(sys.argv) > 1 else sys.stdin

    for line in iter_lines(fp):
        # Skip status / header lines
        if any(x in line for x in SKIP_CONTAINS):
            continue
        if any(p in line for p in SKIP_PREFIXES):
            continue

        m = ROW_RE.match(line)
        if not m:
            continue

        user = m.group(1).strip()
        # Additional sanity: ignore lines that accidentally capture header-like tokens
        if user in ("LDAP", "SMB", "WINRM", "RDP"):
            continue

        print(user)

    if fp is not sys.stdin:
        fp.close()

if __name__ == "__main__":
    main()
