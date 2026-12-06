#!/usr/bin/env python3
import re, sys, datetime as dt, calendar, os
t = open(sys.argv[1]).read(); eff = dt.date.fromisoformat(sys.argv[2])
def addm(d, m):
    y, mo = divmod(d.month - 1 + m, 12); y += d.year; mo += 1
    return dt.date(y, mo, min(d.day, calendar.monthrange(y, mo)[1]))
rows = []
m = re.search(r"initial term of (\d+) months", t)
if m:
    end = addm(eff, int(m.group(1))); rows.append(("term_end", end, m.group(0)))
    n = re.search(r"at least (\d+) days written notice before the end", t)
    if n: rows.append(("non_renewal_notice_deadline", end - dt.timedelta(days=int(n.group(1))), n.group(0)))
p = re.search(r"within (\d+) days of the invoice", t)
if p: print("payment_terms=net %s" % p.group(1))
for k, d, src in rows: print("%s,%s,%s" % (k, d.isoformat(), src))
if len(sys.argv) > 3:
    os.makedirs(os.path.dirname(sys.argv[3]) or ".", exist_ok=True)
    ev = "".join("BEGIN:VEVENT\r\nUID:%s-%s@lp\r\nDTSTAMP:%sT000000Z\r\nDTSTART;VALUE=DATE:%s\r\nSUMMARY:%s\r\nEND:VEVENT\r\n" % (k, d.isoformat(), eff.strftime("%Y%m%d"), d.strftime("%Y%m%d"), k.replace("_", " ")) for k, d, _ in rows)
    open(sys.argv[3], "w").write("BEGIN:VCALENDAR\r\nVERSION:2.0\r\nPRODID:-//lp//contract-deadlines//EN\r\n" + ev + "END:VCALENDAR\r\n")
