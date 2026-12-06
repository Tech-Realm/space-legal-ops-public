# Find which standard clauses a contract contains or is missing, with the clause text for each found one

## Goal

A present/missing table for standard commercial clauses (term, termination, renewal, payment, confidentiality, limitation of liability, indemnity, governing law, assignment, dispute resolution, force majeure, data protection) with the matching clause number and first line.

Verified by: Fixture MSA: 9 clauses found, dispute resolution / force majeure / data protection reported missing.

## Steps

1. Convert the contract to text.
2. Run `python3 code/clauses.py contract.txt`.
3. For each MISSING clause decide if it matters for this deal; ask a lawyer if unsure.

## Edge cases

- Pattern search can miss unusual wording; a missing result means 'not found by keyword', so skim the document too.
- Schedules and annexes are searched as well.

## Don'ts

- Don't present the output as legal advice; a qualified lawyer reviews anything that will be signed.
