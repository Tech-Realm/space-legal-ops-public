# Find broken internal cross-references ("Section 9.1", "Schedule 3") in a contract draft

## Goal

A list of Section/Clause/Schedule references that point to numbers that do not exist in the document.

Verified by: Fixture MSA references Section 9.1 and Section 2.4 that do not exist; both are reported, valid refs are not.

## Steps

1. Run `python3 code/xref.py draft.txt`.
2. Fix each broken reference in the source document.
3. Re-run after any renumbering.

## Edge cases

- Schedules that are separate files are reported as missing unless their headings are in the text (use --schedules 1,2 to declare them).

## Don'ts

- Don't present the output as legal advice; a qualified lawyer reviews anything that will be signed.
