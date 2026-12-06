#!/usr/bin/env python3
import re, sys
PAT = {"term": r"\b(initial term|term of)\b", "termination": r"\bterminat", "auto-renewal": r"\b(automatically renew|auto-?renew)",
       "payment": r"\b(shall pay|payment terms|invoice)", "confidentiality": r"\bconfidential", "limitation-of-liability": r"\b(total liability|limitation of liability|liability shall not exceed)",
       "indemnity": r"\bindemnif", "governing-law": r"\bgoverned by the laws?\b", "assignment": r"\bassign", "dispute-resolution": r"\b(arbitration|mediation|dispute resolution)\b",
       "force-majeure": r"\bforce majeure\b", "data-protection": r"\b(personal data|data protection|GDPR)\b"}
lines = open(sys.argv[1]).read().splitlines(); miss = 0
for name, rx in PAT.items():
    hit = next((l.strip() for l in lines if re.search(rx, l, re.I) and re.match(r"\s*\d+\.\d+", l)), None)
    if hit: print("FOUND   %-24s %s" % (name, hit[:90]))
    else: print("MISSING %s" % name); miss += 1
print("found=%d missing=%d" % (len(PAT) - miss, miss))
