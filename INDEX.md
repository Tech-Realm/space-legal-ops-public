<!-- lp:generated:start -->
# Legal ops (public packs): pack index

Space `legal-ops-public` · category business · visibility public-approved · owner waleed

## legal-ops

### clause-finder 1.0.0

Find which standard clauses a contract contains or is missing, with the clause text for each found one

Goal: A present/missing table for standard commercial clauses (term, termination, renewal, payment, confidentiality, limitation of liability, indemnity, governing law, assignment, dispute resolution, force majeure, data protection) with the matching clause number and first line. Verified by: Fixture MSA: 

- path: `clause-finder/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via local-python · reliability 8/8

### contract-deadlines 1.0.0

Turn a contract's term, renewal-notice and payment periods into a dated deadline list and a calendar file

Goal: A CSV and .ics of key dates from a contract: term end, last day to give non-renewal notice, payment due offset, confidentiality end, computed from the effective date. Verified by: Fixture MSA effective 2026-03-01: term ends 2027-03-01, non-renewal notice deadline 2026-12-31, payment net 45.

- path: `contract-deadlines/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via local-python · reliability 8/8

### contract-redline-compare 1.0.0

Produce a redline (HTML with insertions and deletions) and a change summary between two versions of a contract

Goal: An HTML redline (deleted text struck in red, inserted text underlined in green) plus a list of changed clauses, from two plain-text versions of a document. Verified by: Fixture versions differ in 3 clauses (3.1, 4.1, 7.x); the summary lists exactly those and the HTML contains <del>/<ins> marks.

- path: `contract-redline-compare/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via local-python · reliability 8/8

### cross-reference-check 1.0.0

Find broken internal cross-references ("Section 9.1", "Schedule 3") in a contract draft

Goal: A list of Section/Clause/Schedule references that point to numbers that do not exist in the document. Verified by: Fixture MSA references Section 9.1 and Section 2.4 that do not exist; both are reported, valid refs are not.

- path: `cross-reference-check/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via local-python · reliability 8/8

### defined-terms-check 1.0.0

Check a contract's defined terms: list terms used but never defined and terms defined but never used

Goal: Two lists for a draft: capitalised terms used without a definition, and defined terms never used again, so drafting errors are fixed before review. Verified by: Fixture: "Licensor" and "Confidential Information" reported as undefined; "Deliverables" defined but used elsewhere; no false positives for

- path: `defined-terms-check/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via local-python · reliability 8/10

### nda-redflag-scan 1.0.0

Flag common NDA red flags (perpetual term, non-solicit, IP/feedback assignment, everything-is-confidential) before signing

Goal: A list of flagged NDA clauses with why each matters and a typical counter-position, plus checks for missing standard carve-outs. Verified by: Fixture NDA raises the 4 expected flags and reports the missing standard exclusions.

- path: `nda-redflag-scan/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via local-python · reliability 8/8
<!-- lp:generated:end -->
