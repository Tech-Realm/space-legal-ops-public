<!-- lp:generated:start -->
# Legal ops (public packs): pack index

Space `legal-ops-public` · category business · visibility public-approved · owner waleed

## business

### legal-ops-toolkit 1.0.0

5 small legal ops tools in one pack, each with its own spec, fixture and check: clause-finder, contract-deadlines, cross-reference-check, defined-terms-check, nda-redflag-scan.

Goal: Pick the tool for the job, read its own spec, run it from its folder.

- path: `legal-ops-toolkit/`
- keys: none
- tools: python3
- tested with: claude-fable-5-2
- checks: L1 executed · 6/6 via local · reliability 1/1

## legal-ops

### contract-redline-compare 1.0.0

Produce a redline (HTML with insertions and deletions) and a change summary between two versions of a contract

Goal: An HTML redline (deleted text struck in red, inserted text underlined in green) plus a list of changed clauses, from two plain-text versions of a document. Verified by: Fixture versions differ in 3 clauses (3.1, 4.1, 7.x); the summary lists exactly those and the HTML contains <del>/<ins> marks.

- path: `contract-redline-compare/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via local-python · reliability 8/8
<!-- lp:generated:end -->
