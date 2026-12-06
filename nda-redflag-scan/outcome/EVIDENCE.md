# Evidence: nda-redflag-scan

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check nda-redflag-scan`.

## Checks

```yaml
checks:
  - name: flags
    run: "python3 code/nda_scan.py outcome/fixtures/nda.txt"
    expect_regex: "perpetual[\\s\\S]*non-solicit[\\s\\S]*IP / feedback[\\s\\S]*flags=4 missing_exclusions=4"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:15:02 | local-python | default | darwin-a8f040c2 | PASS | 0.03 |
| 2026-12-04T00:21:00 | local-python | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T17:59:49 | local-python | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T17:59:49 | local-python | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T17:59:49 | local-python | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T18:12:29 | local-python | default | darwin-a8f040c2 | PASS | 0.32 |
| 2026-12-04T18:12:29 | local-python | default | darwin-a8f040c2 | PASS | 0.24 |
| 2026-12-04T18:12:30 | local-python | default | darwin-a8f040c2 | PASS | 0.48 |

## Inputs (fixtures)

- `outcome/fixtures/nda.txt`

