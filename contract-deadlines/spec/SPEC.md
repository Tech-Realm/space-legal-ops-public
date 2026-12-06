# Turn a contract's term, renewal-notice and payment periods into a dated deadline list and a calendar file

## Goal

A CSV and .ics of key dates from a contract: term end, last day to give non-renewal notice, payment due offset, confidentiality end, computed from the effective date.

Verified by: Fixture MSA effective 2026-03-01: term ends 2027-03-01, non-renewal notice deadline 2026-12-31, payment net 45.

## Steps

1. Run `python3 code/deadlines.py contract.txt 2026-03-01 out/deadlines.ics`.
2. Check each date against the clause text printed next to it.
3. Import the .ics into the team calendar with a reminder 14 days before each notice deadline.

## Edge cases

- Business-day vs calendar-day notice periods: this computes calendar days; adjust if the contract says business days.
- Month arithmetic clamps to the last day of shorter months.

## Don'ts

- Don't present the output as legal advice; a qualified lawyer reviews anything that will be signed.
- Don't rely on the calendar alone for termination notices; diarise them with an owner.
