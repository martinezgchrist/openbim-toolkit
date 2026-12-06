# Development Standards

## 1. General rules

- Keep each module focused on one workflow.
- Prefer explicit behavior over hidden side effects.
- Use descriptive English identifiers in source code.
- Write user documentation in English and Spanish where practical.
- Avoid unnecessary dependencies and global state.
- Do not include client models, confidential data, API keys, or credentials.

## 2. Python conventions

- Target the Python language features supported by the declared Dynamo CPython 3 environment.
- Use four spaces for indentation.
- Use snake_case for functions and variables.
- Use PascalCase for classes.
- Use uppercase names only for constants.
- Add docstrings to public functions and non-obvious logic.
- Keep functions small and validate inputs at module boundaries.
- Avoid broad exception handling unless the exception is logged and represented in the output.

## 3. Revit API practices

- Unwrap Dynamo elements at the entry-point boundary.
- Check for null or invalid elements before API access.
- Isolate version-sensitive API calls.
- Use stable parameter identifiers where possible.
- Convert internal units explicitly for reports and exports.
- Do not start or commit Revit transactions in read-only tools.
- For write tools, document transaction ownership, rollback behavior, and failure handling.

## 4. Data and output practices

- Return structured dictionaries/lists rather than display-only strings.
- Use stable field names and document their types.
- Distinguish missing, empty, invalid, skipped, and failed states.
- Preserve valid values such as numeric zero and Boolean false.
- Include units for quantities and numeric measurements.
- Make output deterministic where practical.

## 5. Documentation requirements

Every module should include:
- README in English and Spanish, or a documented reason for language coverage being staged.
- Purpose and workflow.
- Environment and dependencies.
- Input/output specification.
- Installation and execution steps.
- Example output.
- Known limitations.
- Tested Revit/Dynamo versions and test date.

## 6. Git workflow

- Use short, descriptive branches: feature/name, fix/name, docs/name.
- Keep each pull request focused.
- Use imperative commit messages, for example: Add parameter validation rules.
- Link pull requests to related issues.
- Update CHANGELOG.md when user-visible behavior changes.
- Never commit generated caches, temporary files, or proprietary project content.

## 7. Review checklist

Before merging, verify:
- The change solves the issue described.
- Inputs are validated.
- Outputs and errors are documented.
- No unintended model modifications occur.
- Compatibility statements match actual tests.
- Documentation and changelog are updated.
- No confidential or licensed third-party material has been added without permission.
