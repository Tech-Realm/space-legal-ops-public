# legal-ops-toolkit

**Saves:** Looking for and vetting 5 separate small packs: one install, one set of checks.
**Insight:** Each tool is small on its own; together, with fixtures and checks, they cover the routine legal ops jobs an agent otherwise rewrites each time.

This pack merges 5 earlier single-purpose packs. Nothing was rewritten: each tool keeps its own folder, spec, code, fixture and check.

## Goal

Pick the tool for the job, read its own spec, run it from its folder.

## Tools

| Tool | What it does | Spec |
|---|---|---|
| `clause-finder` | Find which standard clauses a contract contains or is missing, with the clause text for each found one | `tools/clause-finder/spec/SPEC.md` |
| `contract-deadlines` | Turn a contract's term, renewal-notice and payment periods into a dated deadline list and a calendar file | `tools/contract-deadlines/spec/SPEC.md` |
| `cross-reference-check` | Find broken internal cross-references ("Section 9.1", "Schedule 3") in a contract draft | `tools/cross-reference-check/spec/SPEC.md` |
| `defined-terms-check` | Check a contract's defined terms: list terms used but never defined and terms defined but never used | `tools/defined-terms-check/spec/SPEC.md` |
| `nda-redflag-scan` | Flag common NDA red flags (perpetual term, non-solicit, IP/feedback assignment, everything-is-confidential) before signing | `tools/nda-redflag-scan/spec/SPEC.md` |

## Routes (free first)

1. `local` (free): `cd tools/<tool>` and run the command in that tool's spec.

## Steps

1. Find the tool in the table.
2. `cd tools/<tool>` and follow `spec/SPEC.md` there (commands are written relative to that folder).
3. `lp pack check` on this pack runs every tool's check.

## Edge cases

- Each tool states its own limits in its spec.
- The old pack ids are archived, not deleted: `archive-2026-12/<tool>` holds the original pack.

## Don'ts

- Don't treat a tool's output as professional advice (legal, medical, engineering sign-off); they are calculators and checkers.

## Evidence

Every tool's original check runs unchanged from its folder; see `outcome/checks.yaml`.
