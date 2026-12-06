# Flag common NDA red flags (perpetual term, non-solicit, IP/feedback assignment, everything-is-confidential) before signing

## Goal

A list of flagged NDA clauses with why each matters and a typical counter-position, plus checks for missing standard carve-outs.

Verified by: Fixture NDA raises the 4 expected flags and reports the missing standard exclusions.

## Steps

1. Run `python3 code/nda_scan.py nda.txt`.
2. For each flag, decide accept / counter (suggested counter is printed).
3. Send counter-points to the other side after human review.

## Edge cases

- A mutual NDA can still be one-sided in detail; read obligations for both parties.

## Don'ts

- Don't present the output as legal advice; a qualified lawyer reviews anything that will be signed.
