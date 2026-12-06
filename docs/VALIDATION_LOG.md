# Validation Log

## Purpose

This file records observed validation evidence for OpenBIM Toolkit. It is intentionally not pre-populated with assumed PASS results.

A planned test is not a completed test. A version is considered validated only when the relevant workflow has been executed in that environment and the evidence has been reviewed.

## Environment record

Complete one record for each tested environment.

| Field | Value |
|---|---|
| Validation ID | VAL-YYYY-NNN |
| Module and version/commit | |
| Operating system | |
| Revit version and full build | |
| Dynamo version | |
| Python engine and version | |
| Test model | Disposable/non-confidential model description |
| Validation date | YYYY-MM-DD |
| Tester | |
| Overall result | NOT RUN / PASS / FAIL / BLOCKED |
| Evidence reference | Non-confidential screenshot, log, or test artifact |

## Parameter Checker test record

Use the test cases in [Testing Strategy](TESTING_STRATEGY.md#5-parameter-checker-initial-test-plan). Record the actual outcome for every applicable case.

| Test ID | Actual result | Status | Notes / evidence |
|---|---|---|---|
| PM-001 | | NOT RUN | |
| PM-002 | | NOT RUN | |
| PM-003 | | NOT RUN | |
| PM-004 | | NOT RUN | |
| PM-005 | | NOT RUN | |
| PM-006 | | NOT RUN | |
| PM-007 | | NOT RUN | |
| PM-008 | | NOT RUN | |
| PM-009 | | NOT RUN | |
| PM-010 | | NOT RUN | |

## Defect and observation log

| ID | Observation | Severity | Reproduction steps | Resolution / follow-up |
|---|---|---|---|---|
| OBS-001 | | | | |

## Acceptance criteria

A validation record may be marked PASS only when:

1. The tested Revit, Dynamo, and Python versions are recorded.
2. All critical test cases for the module have actual observed outcomes.
3. No unresolved critical defect prevents the documented workflow.
4. The output is checked against the expected result.
5. Evidence is retained without confidential project information.
6. Known limitations are documented in the module guide.

## Current status

**Parameter Checker: NOT INTEGRATION-TESTED.**

The test cases currently documented in the repository are a test plan, not evidence of execution. No Revit/Dynamo release is claimed as verified by this log.
