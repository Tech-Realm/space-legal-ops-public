#!/usr/bin/env python3
import re, sys
t = open(sys.argv[1]).read()
defined = set(re.findall(r'["“]([A-Z][A-Za-z ]+?)["”]\s+means', t)) | set(re.findall(r'\((?:the\s+)?["“]([A-Z][A-Za-z ]+?)["”]\)', t))
body = re.sub(r'["“][A-Z][A-Za-z ]+?["”]', "", t)
body = re.sub(r"(?m)^\d+\.\s.*$|^[A-Z][A-Z ]+$", "", body)  # headings are not term uses
STOP = {"This", "The", "Each", "Either", "Neither", "Section", "Schedule", "Agreement", "Late", "All", "If", "Any", "No"}
used = set()
for m in re.finditer(r"(?<![.\n]\s)(?<!^)\b([A-Z][a-z]+(?:\s[A-Z][a-z]+)*)\b", body):
    used.add(m.group(1))
cands = {u for u in used if u not in STOP and not re.match(r"(England|Wales|March|Example|Sample|Supplier Ltd|Customer Inc|Ltd|Inc|State|New York)$", u)}
undefined = sorted(c for c in cands if c not in defined and not any(c in d or d in c for d in defined))
unused = sorted(d for d in defined if len(re.findall(r"\b%s\b" % re.escape(d), body)) == 0)
print("defined=%s" % ",".join(sorted(defined)))
print("undefined_used=%s" % ",".join(undefined)); print("defined_unused=%s" % ",".join(unused))
