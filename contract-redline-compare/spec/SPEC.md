# Produce a redline (HTML with insertions and deletions) and a change summary between two versions of a contract

## Goal

An HTML redline (deleted text struck in red, inserted text underlined in green) plus a list of changed clauses, from two plain-text versions of a document.

Verified by: Fixture versions differ in 3 clauses (3.1, 4.1, 7.x); the summary lists exactly those and the HTML contains <del>/<ins> marks.

## Steps

1. Convert both versions to text (`pdftotext -layout a.pdf a.txt`; for .docx use `textutil -convert txt` on macOS).
2. Run `python3 code/redline.py old.txt new.txt out/redline.html`.
3. Read the clause summary first, then open the HTML to review each change.

## Edge cases

- Re-numbered clauses show as changes in many places; compare by heading text if numbering moved.
- Formatting-only changes (bold, fonts) are invisible in text diff.

## Don'ts

- Don't present the output as legal advice; a qualified lawyer reviews anything that will be signed.
- Don't send the redline to the other side without a human review.
