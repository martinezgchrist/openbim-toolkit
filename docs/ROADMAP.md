# Project Roadmap

This roadmap communicates priorities, not guaranteed delivery dates. Work may change based on technical findings and community feedback.

## Phase 0 — Project foundation
**Status: In progress**

- [x] Establish public repository and MIT license.
- [x] Publish bilingual project overview.
- [x] Add contribution, security, and conduct guidance.
- [x] Define initial compatibility target.
- [x] Publish Parameter Checker prototype.
- [ ] Review project architecture and development standards.
- [ ] Establish Revit-hosted validation evidence.

## Phase 1 — Parameter Manager
**Priority: High**

- [ ] Validate Parameter Checker in a controlled Revit model.
- [ ] Improve parameter identification using built-in identifiers and shared-parameter GUIDs.
- [ ] Define handling for duplicate parameter names.
- [ ] Add unit-aware value formatting.
- [ ] Add test cases and example Dynamo graph.
- [ ] Publish a documented first release when validation gates are met.

## Phase 2 — Model Audit
**Priority: High**

- [ ] Define a reusable audit result schema.
- [ ] Implement selected element and property checks.
- [ ] Add configurable rules and severity levels.
- [ ] Export audit results in a structured format.
- [ ] Document repeatable quality-control workflows.

## Phase 3 — Quantity Takeoff
**Priority: Medium**

- [ ] Define quantity extraction scope and supported categories.
- [ ] Establish unit and rounding policies.
- [ ] Provide consistent CSV/XLSX export contracts.
- [ ] Validate totals against controlled schedules.

## Phase 4 — Documentation and Model Utilities
**Priority: Medium**

- [ ] Add documentation automation helpers.
- [ ] Add selected model inspection and cleanup utilities.
- [ ] Define safe behavior for any operation that modifies a model.

## Phase 5 — Data exchange
**Priority: Exploratory**

- [ ] Evaluate IFC-related workflows and library options.
- [ ] Define supported exchange use cases.
- [ ] Document mapping, validation, and data-loss limitations.

## Release policy

A release should include:
- Version number and release notes.
- List of added, changed, and fixed behavior.
- Tested Revit/Dynamo/Python environments.
- Installation and usage instructions.
- Known limitations and unresolved defects.

A roadmap checkbox should only be marked complete when the work is merged and its acceptance criteria are met.
