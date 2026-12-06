# Evidence: contract-redline-compare

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check contract-redline-compare`.

## Checks

```yaml
checks:
  - name: clause-summary
    run: "python3 code/redline.py outcome/fixtures/v1.txt outcome/fixtures/v2.txt out/redline.html | tr '\\n' ';'"
    expect_stdout: "CHANGED 3.1;CHANGED 4.1;CHANGED 7.1;ADDED 7.2;changed_clauses=4;"
  - name: html-marks
    run: "python3 code/redline.py outcome/fixtures/v1.txt outcome/fixtures/v2.txt out/redline.html >/dev/null && grep -c '<del' out/redline.html"
    expect_regex: "^[1-9]"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:15:02 | local-python | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T00:20:59 | local-python | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T17:59:47 | local-python | default | darwin-a8f040c2 | PASS | 0.28 |
| 2026-12-04T17:59:48 | local-python | default | darwin-a8f040c2 | PASS | 0.31 |
| 2026-12-04T17:59:48 | local-python | default | darwin-a8f040c2 | PASS | 0.31 |
| 2026-12-04T18:12:26 | local-python | default | darwin-a8f040c2 | PASS | 0.49 |
| 2026-12-04T18:12:26 | local-python | default | darwin-a8f040c2 | PASS | 0.47 |
| 2026-12-04T18:12:27 | local-python | default | darwin-a8f040c2 | PASS | 1.15 |

## Inputs (fixtures)

- `outcome/fixtures/v1.txt`
- `outcome/fixtures/v2.txt`

