# Evidence: contract-deadlines

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check contract-deadlines`.

## Checks

```yaml
checks:
  - name: dates
    run: "python3 code/deadlines.py outcome/fixtures/msa.txt 2026-03-01 out/d.ics | cut -d, -f1,2 | tr '\\n' ';'"
    expect_stdout: "payment_terms=net 45;term_end,2027-03-01;non_renewal_notice_deadline,2026-12-31;"
  - name: ics-valid
    run: "python3 code/deadlines.py outcome/fixtures/msa.txt 2026-03-01 out/d.ics >/dev/null && grep -c BEGIN:VEVENT out/d.ics"
    expect_stdout: "2"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:15:01 | local-python | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T00:20:59 | local-python | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T17:59:46 | local-python | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T17:59:46 | local-python | default | darwin-a8f040c2 | PASS | 0.42 |
| 2026-12-04T17:59:47 | local-python | default | darwin-a8f040c2 | PASS | 0.32 |
| 2026-12-04T18:12:25 | local-python | default | darwin-a8f040c2 | PASS | 1.86 |
| 2026-12-04T18:12:25 | local-python | default | darwin-a8f040c2 | PASS | 0.69 |
| 2026-12-04T18:12:26 | local-python | default | darwin-a8f040c2 | PASS | 0.51 |

## Inputs (fixtures)

- `outcome/fixtures/msa.txt`

