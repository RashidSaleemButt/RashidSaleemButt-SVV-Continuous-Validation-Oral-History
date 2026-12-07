# Task 1: Software Quality Validation Criteria

| ID | Quality attribute | Validation criterion | Expected result |
|---|---|---|---|
| VC-01 | Security (permission control) | An administrator tries to publish an interview without the interviewee's permission | Publication is blocked and the interview stays private (100% of attempts) |
| VC-02 | Functional correctness | An interview is submitted with a missing title, interviewee, date or recording | Every incomplete record is rejected (4 of 4 cases) |
| VC-03 | Security (privacy) | A public user searches for a term that matches a private interview | 0 private interviews appear in the results |
| VC-04 | Reliability | The add, publish and search workflow is re-run after every code change | The workflow completes with correct results and no unexpected errors |
| VC-05 | Performance | Search is run 20 times over 10,000 interviews | Every search finishes within 2 seconds |
| VC-06 | Maintainability | The cyclomatic complexity of each function is measured | No function exceeds a complexity of 10 |
| VC-07 | Usability | A form is submitted without a title | An error message names the missing field |

The limits of 2 seconds, 10,000 records and complexity 10 are proposed targets. The scenario does not specify them, so they should be agreed with the organization.
