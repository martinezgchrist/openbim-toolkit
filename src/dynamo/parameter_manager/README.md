# Parameter Checker

**Purpose:** audit selected Revit elements for the presence and completion of named parameters.

## Dynamo inputs

| Input | Expected value | Description |
|---|---|---|
| IN[0] | Revit element or list | Elements to inspect |
| IN[1] | String or list of strings | Parameter names to inspect |

## Output

OUT is a dictionary containing:
- results: one record for each element/parameter pair.
- summary: total checks and counts by status.

### Status definitions
- OK: the parameter exists and has a value. Numeric zero is valid.
- EMPTY: the parameter exists but has no value or contains an empty string.
- MISSING: LookupParameter did not find the parameter.

## Run in Dynamo
1. Open a non-production Revit test model.
2. Create a Dynamo graph and add a Python Script node.
3. Select the CPython 3 engine.
4. Connect target Revit elements to IN[0].
5. Connect parameter names to IN[1].
6. Paste the contents of parameter_checker.py into the node and run the graph.

Parameter names are localized and may not be unique. This prototype uses LookupParameter. For robust production workflows, prefer built-in parameter identifiers or shared-parameter GUIDs.

## Limitations
- Double values are returned in Revit internal units; convert them before reporting or exporting.
- The script does not modify the model.
- Revit/Dynamo compatibility has not yet been validated for every target release.
- ElementId.Value availability must be checked against the exact Revit API build.
- Test with a disposable model before production use.
