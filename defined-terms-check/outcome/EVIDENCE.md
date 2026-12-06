# Evidence: defined-terms-check

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check defined-terms-check`.

## Checks

```yaml
checks:
  - name: undefined-terms
    run: "python3 code/terms.py outcome/fixtures/msa.txt"
    expect_regex: "undefined_used=Confidential Information,Licensor\\n"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 8 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:15:02 | local-python | default | darwin-a8f040c2 | FAIL | 0.04 |
| 2026-12-04T00:15:12 | local-python | default | darwin-a8f040c2 | FAIL | 0.04 |
| 2026-12-04T00:15:21 | local-python | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T00:20:59 | local-python | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T17:59:49 | local-python | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T17:59:49 | local-python | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T17:59:49 | local-python | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T18:12:29 | local-python | default | darwin-a8f040c2 | PASS | 0.96 |
| 2026-12-04T18:12:29 | local-python | default | darwin-a8f040c2 | PASS | 0.23 |
| 2026-12-04T18:12:30 | local-python | default | darwin-a8f040c2 | PASS | 0.31 |

## Inputs (fixtures)

- `outcome/fixtures/msa.txt`

