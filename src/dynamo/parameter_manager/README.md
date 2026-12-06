# Parameter Checker

**Purpose:** inspect selected Revit elements and report whether named parameters are present and populated.

## Dynamo inputs

| Input | Expected value | Description |
|---|---|---|
| IN[0] | Revit element or list | Elements to inspect |
| IN[1] | String or list of strings | Parameter names to inspect |

A single element and a single parameter name are accepted. Null elements and invalid/blank parameter-name inputs are skipped and counted in the summary.

## Output contract

OUT is a dictionary with two keys:

- `results`: one record per valid element/parameter pair.
- `summary`: aggregate counts.

Each result contains `element_id`, `parameter`, `status`, `value`, and `error`. The `error` field is null unless the check fails unexpectedly.

### Status definitions

| Status | Meaning |
|---|---|
| `OK` | Parameter exists and has a value. Numeric zero is valid. |
| `EMPTY` | Parameter exists but has no value or an empty string. |
| `MISSING` | `LookupParameter` did not find the requested name. |
| `ERROR` | The check raised an exception. Inspect the record's `error` field. |

The summary includes counts for each status, skipped elements, and invalid parameter-name inputs.

## Run in Dynamo

1. Open a disposable Revit test model.
2. Create a Dynamo graph and add a Python Script node.
3. Select the CPython 3 engine.
4. Connect Revit elements to `IN[0]`.
5. Connect parameter names as strings to `IN[1]`.
6. Paste the complete contents of `parameter_checker.py` into the node.
7. Run the graph and inspect `OUT`. Review both the detailed results and summary.

## Interpretation and data handling

- `Double` values are returned in Revit internal units. Convert them before presenting or exporting quantities.
- `Integer` values are returned as integers; zero is a valid value.
- `ElementId` values are returned as strings to keep identifiers consistent in tabular exports.
- The tool reads model data only; it does not change elements or parameters.
- A `MISSING` result means the name lookup did not find a parameter. It does not prove that an equivalent parameter is absent under another localized name or identifier.
- `LookupParameter` is name- and language-dependent and can be ambiguous when multiple parameters share a display name. Use built-in parameter identifiers or shared-parameter GUIDs for deterministic production workflows.

## Limitations and validation status

- Revit 2024-2026 with Dynamo CPython 3 is the intended target range, not a claim of verified compatibility.
- The script has not yet been integration-tested in a live Revit/Dynamo environment.
- API members such as `ElementId.Value` and the fallback `IntegerValue` must be verified against the exact Revit build.
- Exceptions are captured per element/parameter pair so one failed check does not stop the remaining checks. This does not replace integration testing.
- Test on a disposable model before using results in production deliverables.

## Validation record

Record each real Revit/Dynamo test environment and its observed outcomes in the [Validation Log](../../../docs/VALIDATION_LOG.md). The current integration status is not tested.

## Troubleshooting

| Symptom | Check |
|---|---|
| No result records | Confirm IN[0] contains valid elements and IN[1] contains non-empty strings. |
| Many `MISSING` results | Check spelling, Revit language, parameter binding, and whether the parameter is available on the selected category. |
| `ERROR` status | Read the record's `error` field and record Revit/Dynamo/Python versions for diagnosis. |
| Values appear in unexpected units | Remember that `Double` values are in Revit internal units. |
