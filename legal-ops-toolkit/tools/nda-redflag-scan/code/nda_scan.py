#!/usr/bin/env python3
import re, sys
t = open(sys.argv[1]).read(); flags = 0
RULES = [(r"\bin perpetuity\b|\bindefinitely\b", "perpetual confidentiality", "counter: 2-5 years (trade secrets can survive longer)"),
         (r"\b(solicit|hire)\b", "non-solicit inside an NDA", "counter: remove, or limit to people we worked with and allow general job ads"),
         (r"\bassigns?\b.*\b(feedback|improvements|intellectual property)", "IP / feedback assignment", "counter: delete; an NDA should not transfer IP"),
         (r"whether marked or not", "everything is confidential", "counter: marked or reasonably understood as confidential")]
for rx, name, counter in RULES:
    m = re.search(rx, t, re.I)
    if m: flags += 1; print("FLAG %-28s %s" % (name, counter))
EXC = {"public domain": r"public(ly)? (domain|available)", "already known": r"already (known|in .* possession)", "independently developed": r"independently developed", "received from third party": r"third party without"}
missing = [k for k, rx in EXC.items() if not re.search(rx, t, re.I)]
if missing: print("MISSING standard exclusions: " + ", ".join(missing))
print("flags=%d missing_exclusions=%d" % (flags, len(missing)))
