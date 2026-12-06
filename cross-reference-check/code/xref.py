#!/usr/bin/env python3
import re, sys
t = open(sys.argv[1]).read()
sch = set(sys.argv[sys.argv.index("--schedules") + 1].split(",")) if "--schedules" in sys.argv else set()
have = set(re.findall(r"(?m)^(\d+(?:\.\d+)?)\s", t)) | set(re.findall(r"(?m)^(\d+)\.\s", t))
sch |= set(re.findall(r"(?m)^Schedule (\d+)", t))
bad = []
for kind, n in re.findall(r"\b(Section|Clause|Schedule)\s+(\d+(?:\.\d+)?)", t):
    ok = n in sch if kind == "Schedule" else n in have
    if not ok: bad.append("%s %s" % (kind, n))
for b in sorted(set(bad)): print("BROKEN", b)
print("broken=%d" % len(set(bad)))
