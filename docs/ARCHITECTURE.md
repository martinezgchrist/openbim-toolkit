# Architecture Overview

## 1. Architectural approach

OpenBIM Toolkit follows a modular, workflow-oriented architecture. Each tool should solve one clearly defined task and expose a predictable interface.

The initial runtime is Dynamo CPython 3 with access to the Revit API. The repository separates user-facing Dynamo entry points, reusable Python logic, documentation, examples, and tests.

## 2. Proposed repository layers

| Layer | Responsibility |
|---|---|
| Dynamo entry points | Read Dynamo inputs, unwrap Revit elements, call core functions, and format outputs |
| Core logic | Implement checks and transformations independently where possible |
| Revit adapter | Encapsulate Revit API access and version-sensitive operations |
| Data contracts | Define stable input/output structures, statuses, and metadata |
| Examples | Provide sample graphs, datasets, and usage scenarios |
| Tests | Validate pure Python logic and record Revit-hosted test evidence |

## 3. Proposed source layout

```text
src/
  dynamo/
    parameter_manager/
    model_audit/
    quantity_takeoff/
    documentation/
    model_utilities/
  python/
    core/
    adapters/
    contracts/
    utilities/
examples/
tests/
docs/
```

This layout is a target structure. Directories should be created when a module has real content, not as empty placeholders.

## 4. Module interface

Each tool should document:

- Purpose and intended user.
- Revit/Dynamo/Python environment.
- Inputs, including accepted types and whether null values are allowed.
- Outputs, including field names and data types.
- Status and error conventions.
- Whether the operation is read-only or modifies the model.
- Known limitations and tested versions.

## 5. Output conventions

Where applicable, audit tools should return structured records rather than formatted strings. A record should identify:
- Element identifier.
- Check or rule identifier.
- Status.
- Value or observed condition.
- Message or explanation.
- Optional context such as category or parameter identifier.

Use consistent status values across modules where possible. A suggested baseline is PASS, FAIL, WARNING, SKIPPED, and ERROR. Module-specific statuses may be retained when they convey a distinct domain meaning.

## 6. Revit API boundary

Revit API objects should remain inside the Revit/Dynamo execution context. Core logic should receive simple values or small adapter interfaces wherever feasible. This improves testability and reduces unnecessary coupling.

Version-sensitive API calls should be isolated in adapters and tested against each declared Revit release.

## 7. Units and identifiers

- Never assume that Revit internal units are display units.
- Include units explicitly in exported numeric data.
- Prefer built-in parameter identifiers or shared-parameter GUIDs over localized parameter names when the workflow allows.
- Treat ElementId as an identifier, not as a business-readable label.
- Document the conversion and serialization rules used by each exporter.

## 8. Safety model

- Inspection tools should be read-only.
- Any future write operation must be clearly identified, require explicit user action, and document transaction behavior.
- Do not silently overwrite parameter values or model data.
- Provide clear failure messages and avoid swallowing exceptions without a diagnostic record.

## 9. Dependency policy

Keep dependencies minimal. Any external package must have a clear purpose, compatible license, documented installation process, and supported runtime. Do not assume packages installed in system Python are available inside Dynamo.
