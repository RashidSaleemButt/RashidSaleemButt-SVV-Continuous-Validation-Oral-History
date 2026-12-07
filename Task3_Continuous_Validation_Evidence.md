# Task 3: Continuous Validation Evidence

## Evidence to Preserve on Every Pipeline Execution

| Evidence required | Information to be recorded |
|---|---|
| Validation test results | Number of tests passed and failed, with the result of each check ID |
| Quality check outcomes | Quality criteria satisfied or not satisfied |
| Failed validation conditions | Check ID, expected result, actual result and error log |
| Software version | Git commit identifier (SHA) and branch name |
| Pipeline execution status | Successful or failed |
| Validation report | Overall summary and release recommendation |
| Execution details | Run number, date and time, who triggered it |
| Test environment | Operating system, Python version, test data size |
| Performance measurements | Slowest search time and number of records |

## Sample Validation Report (defective version, local run)

| Item | Value |
|---|---|
| Tests passed / failed | 3 / 4 |
| Criteria satisfied | VC-04, VC-05, VC-06 |
| Criteria not satisfied | VC-01, VC-02, VC-03, VC-07 |
| Software version | Not available (local run, no Git commit) |
| Pipeline status | Failed (the check script exited with code 1) |
| Overall summary | Not fit for release: permission, privacy and input validation defects |

### Failed Validation Conditions

| ID | Expected | Actual |
|---|---|---|
| VC-01 | Publication blocked | Published without permission |
| VC-02 | 4 of 4 incomplete records rejected | 0 of 4 rejected |
| VC-03 | 0 private results | 1 private result |
| VC-07 | Error message names the missing field | No error message shown |

## Example CI Configuration (GitHub Actions)

This is an illustrative workflow that has not been run. To use it, save it as `.github/workflows/validation.yml` and add a `prototype_validation.py` check script to the repository root.

```yaml
name: Continuous Validation
on: [push, pull_request]

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.13"
      - name: Run validation checks
        shell: bash
        run: |
          {
            echo "Commit: $GITHUB_SHA"
            echo "Branch: $GITHUB_REF_NAME"
            echo "Run: $GITHUB_RUN_NUMBER by $GITHUB_ACTOR"
            echo "Date (UTC): $(date -u)"
            python --version
          } > validation-report.txt
          status=0
          python prototype_validation.py fixed | tee -a validation-report.txt || status=$?
          if [ "$status" -eq 0 ]; then result=Successful; else result=Failed; fi
          echo "Pipeline status: $result" >> validation-report.txt
          exit "$status"
      - name: Preserve evidence
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: validation-evidence-${{ github.sha }}
          path: validation-report.txt
          retention-days: 90
```

`if: always()` saves the evidence even when validation fails, which is when it is most needed.
