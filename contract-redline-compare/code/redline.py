#!/usr/bin/env python3
import difflib, html, re, sys, os
a, b = open(sys.argv[1]).read(), open(sys.argv[2]).read()
ta, tb = re.findall(r"\S+|\s+", a), re.findall(r"\S+|\s+", b)
out = []
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ta, tb, autojunk=False).get_opcodes():
    if op == "equal": out.append(html.escape("".join(ta[i1:i2])))
    if op in ("delete", "replace"): out.append('<del style="color:#b00">%s</del>' % html.escape("".join(ta[i1:i2])))
    if op in ("insert", "replace"): out.append('<ins style="color:#070">%s</ins>' % html.escape("".join(tb[j1:j2])))
if len(sys.argv) > 3:
    os.makedirs(os.path.dirname(sys.argv[3]) or ".", exist_ok=True)
    open(sys.argv[3], "w").write('<!doctype html><meta charset="utf-8"><title>Redline</title><pre style="white-space:pre-wrap;font:14px/1.5 Georgia,serif">%s</pre>' % "".join(out))
def clauses(t): return {m.group(1): m.group(0).strip() for m in re.finditer(r"(?m)^(\d+\.\d+)\s.*$", t)}
ca, cb = clauses(a), clauses(b)
changed = [k for k in sorted(set(ca) | set(cb), key=lambda s: tuple(map(int, s.split(".")))) if ca.get(k) != cb.get(k)]
for k in changed: print("%s %s" % ("ADDED" if k not in ca else "REMOVED" if k not in cb else "CHANGED", k))
print("changed_clauses=%d" % len(changed))
