# Evidence: clause-finder

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check clause-finder`.

## Checks

```yaml
checks:
  - name: found-and-missing
    run: "python3 code/clauses.py outcome/fixtures/msa.txt"
    expect_regex: "MISSING dispute-resolution[\\s\\S]*MISSING force-majeure[\\s\\S]*MISSING data-protection[\\s\\S]*found=9 missing=3"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:15:01 | local-python | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T00:20:59 | local-python | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T17:59:45 | local-python | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T17:59:45 | local-python | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T17:59:45 | local-python | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T18:12:21 | local-python | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T18:12:22 | local-python | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T18:12:22 | local-python | default | darwin-a8f040c2 | PASS | 0.18 |

## Inputs (fixtures)

- `outcome/fixtures/msa.txt`

