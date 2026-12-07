# SVV-Continuous-Validation-Oral-History

**Lab:** Continuous Validation Evidence in CI Pipelines
**Scenario:** Digital Oral History Archive

## Overview
The archive stores recorded interviews, manages publication permissions and makes approved interviews available to the public. This repository defines how its quality is validated automatically whenever developers submit changes.

## Problems Addressed

| Reported problem | Criterion |
|---|---|
| Interviews published without the interviewee's permission | VC-01 |
| System accepts incomplete interview information | VC-02, VC-07 |
| Private interviews appear in public search results | VC-03 |
| Code changes introduce unexpected failures | VC-04, VC-06 |
| Searching many interviews is too slow | VC-05 |

## Contents
- [Task 1: Validation Criteria](Task1_Validation_Criteria.md)
- [Task 2: Automated Validation Checks](Task2_Automated_Validation_Checks.md)
- [Task 3: Continuous Validation Evidence](Task3_Continuous_Validation_Evidence.md)

## CI Validation Flow
Code change → run automated checks → record results → save evidence → pass or fail the pipeline

## Scope Note
No application source code was provided with the scenario. The results in Task 2 come from a local run of a small Python prototype of the archive, not from the organization's system or a CI server.
