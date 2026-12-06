# Compatibility / Compatibilidad

## Target matrix

| Revit | Dynamo | Python engine | Status |
|---|---|---|---|
| 2024 | Bundled Dynamo build | CPython 3 | Planned; needs validation |
| 2025 | Bundled Dynamo build | CPython 3 | Planned; needs validation |
| 2026 | Bundled Dynamo build | CPython 3 | Planned; needs validation |

Dynamo build and Python engine availability can vary by Revit update and installation. Record the full Revit build, Dynamo version, and Python engine when reporting test results.

## API considerations
- Revit API calls must run in the appropriate Dynamo/Revit execution context.
- Parameter names passed to LookupParameter are localized and may not be unique. Prefer built-in parameter identifiers or shared-parameter GUIDs in robust production workflows.
- Double values returned through AsDouble use Revit internal units. Convert units explicitly before presenting or exporting them.
- Validate ElementId API members against each target Revit release.

## Validation status
No Revit-version compatibility claim is verified until the module has been executed in that exact Revit/Dynamo combination. Submit test results through an issue or pull request.
