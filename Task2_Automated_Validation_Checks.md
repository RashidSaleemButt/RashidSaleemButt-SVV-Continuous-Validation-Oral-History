# Task 2: Automated Validation Checks

## Results: version with the reported defects

| ID | Quality attribute | Automated validation check | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|---|
| VC-01 | Security (permission control) | Publish an interview that has no consent | Publication blocked | Published without permission | **Fail** |
| VC-02 | Functional correctness | Submit four records, each missing one required field | 4 of 4 rejected | 0 of 4 rejected | **Fail** |
| VC-03 | Security (privacy) | Search publicly for a private interview | 0 private results | 1 private result | **Fail** |
| VC-04 | Reliability | Regression test of add, publish and search | Workflow succeeds | Workflow succeeded | Pass |
| VC-05 | Performance | Time 20 searches over 10,000 records | Each ≤ 2 s | Slowest: 0.6 ms | Pass |
| VC-06 | Maintainability | Estimate complexity of each function from its syntax tree | ≤ 10 | Highest: 4 | Pass |
| VC-07 | Usability | Submit a record without a title and inspect the error | Message names "title" | No error message shown | **Fail** |

**Summary:** 3 passed, 4 failed. The pipeline should be marked **Failed**.

## Results: corrected version

| ID | Quality attribute | Automated validation check | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|---|
| VC-01 | Security (permission control) | Publish an interview that has no consent | Publication blocked | Publication blocked | Pass |
| VC-02 | Functional correctness | Submit four records, each missing one required field | 4 of 4 rejected | 4 of 4 rejected | Pass |
| VC-03 | Security (privacy) | Search publicly for a private interview | 0 private results | 0 private results | Pass |
| VC-04 | Reliability | Regression test of add, publish and search | Workflow succeeds | Workflow succeeded | Pass |
| VC-05 | Performance | Time 20 searches over 10,000 records | Each ≤ 2 s | Slowest: 0.6 ms | Pass |
| VC-06 | Maintainability | Estimate complexity of each function from its syntax tree | ≤ 10 | Highest: 4 | Pass |
| VC-07 | Usability | Submit a record without a title and inspect the error | Message names "title" | "Missing required fields: title" | Pass |

**Summary:** 7 passed, 0 failed. The pipeline should be marked **Successful**.

## Test Conditions and Limitations
- Results come from a local Python 3.13 run of an in-memory prototype. The defects were deliberately seeded to match the scenario.
- Performance timing excludes database, network and user interface delays, so it does not show how a deployed system would perform. Timings vary between machines.
- The complexity figure is a simplified estimate. A real pipeline should use a dedicated tool such as Radon.
- The usability check covers only error message content. It does not replace testing with users.
