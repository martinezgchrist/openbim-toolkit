# Testing and Validation Strategy

## 1. Purpose

This document defines how OpenBIM Toolkit modules should be tested before compatibility or release claims are made.

## 2. Test levels

### Level 1 — Static validation
- Python syntax compilation.
- Basic repository and documentation checks.
- YAML and workflow file validation where tooling is available.

Static validation does not prove that Revit API calls work.

### Level 2 — Pure Python tests
- Input normalization.
- Status classification.
- Unit conversion helpers.
- Serialization and formatting.
- Error handling for invalid input.

Where possible, keep these functions independent from Revit API objects so they can be tested outside Revit.

### Level 3 — Dynamo/Revit integration tests
Run each module in a controlled Revit model using the declared Dynamo and Python engine versions.

Record:
- Revit release and full build.
- Dynamo version.
- Python engine.
- Windows version.
- Test model description (without confidential project data).
- Test date.
- Test cases and outcomes.

### Level 4 — Workflow acceptance
Confirm that the tool solves the documented user workflow, produces understandable results, and does not modify model data unless explicitly designed to do so.

## 3. Compatibility evidence

A Revit version is considered validated only when the module has passed its relevant integration tests in that release. A target version without test evidence must be labelled planned or unverified.

## 4. Test case template

| Field | Description |
|---|---|
| Test ID | Unique identifier, e.g. PM-001 |
| Objective | What is being verified |
| Preconditions | Model, element, and parameter setup |
| Input | Exact Dynamo input |
| Expected result | Expected output/status |
| Actual result | Observed output/status |
| Environment | Revit/Dynamo/Python build |
| Result | PASS, FAIL, BLOCKED |
| Evidence | Non-confidential screenshot or log reference |

## 5. Parameter Checker initial test plan

| ID | Scenario | Expected behavior |
|---|---|---|
| PM-001 | Parameter exists with a non-empty string | Status OK |
| PM-002 | Parameter exists with an empty string | Status EMPTY |
| PM-003 | Parameter does not exist | Status MISSING |
| PM-004 | Integer parameter value is zero | Status OK |
| PM-005 | Double parameter value is zero | Status OK |
| PM-006 | Boolean-like integer parameter is false/zero | Status OK |
| PM-007 | Input element is null | Safely skipped |
| PM-008 | Parameter name input is empty | No parameter checks generated |
| PM-009 | Multiple elements and multiple parameter names | One result per valid pair |
| PM-010 | ElementId-backed parameter | Identifier returned without runtime error |

These are planned test cases, not completed test results.

## 6. Release gate

Do not mark a module stable until its critical test cases pass in the environments claimed by the release notes. Publish known limitations and unresolved issues.
