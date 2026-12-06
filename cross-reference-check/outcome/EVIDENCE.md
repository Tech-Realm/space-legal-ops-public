# Evidence: cross-reference-check

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check cross-reference-check`.

## Checks

```yaml
checks:
  - name: broken-refs
    run: "python3 code/xref.py outcome/fixtures/msa.txt --schedules 1,2 | tr '\\n' ';'"
    expect_stdout: "BROKEN Section 2.4;BROKEN Section 9.1;broken=2;"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:15:02 | local-python | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T00:20:59 | local-python | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T17:59:48 | local-python | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T17:59:48 | local-python | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T17:59:48 | local-python | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T18:12:27 | local-python | default | darwin-a8f040c2 | PASS | 0.6 |
| 2026-12-04T18:12:27 | local-python | default | darwin-a8f040c2 | PASS | 0.51 |
| 2026-12-04T18:12:28 | local-python | default | darwin-a8f040c2 | PASS | 0.12 |

## Inputs (fixtures)

- `outcome/fixtures/msa.txt`

