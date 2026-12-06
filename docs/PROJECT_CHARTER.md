# OpenBIM Toolkit — Project Charter

## 1. Purpose

OpenBIM Toolkit is an open-source software project focused on practical BIM workflow automation for Autodesk Revit. Its initial implementation uses Dynamo and Python, with a modular design intended to support reusable tools, transparent outputs, and maintainable development.

The project aims to reduce repetitive work, improve model information quality, and make selected BIM checks and data operations more consistent.

## 2. Problem statement

BIM teams routinely perform repetitive tasks involving parameter validation, model inspection, quantity extraction, documentation, and information exchange. These tasks are often implemented as isolated scripts with inconsistent inputs, outputs, assumptions, and documentation.

OpenBIM Toolkit aims to provide a shared structure and common engineering practices for these utilities.

## 3. Objectives

- Develop focused tools for repeatable BIM workflows.
- Establish consistent input, output, error, and reporting conventions.
- Document software and Revit/Dynamo environment requirements.
- Encourage contributions through clear standards and reproducible examples.
- Build a transparent validation record before declaring compatibility.
- Keep the project accessible under the MIT License.

## 4. Initial scope

### In scope
- Dynamo automation using Python and the Revit API.
- Parameter inspection and model data validation.
- Model auditing and quality-control utilities.
- Quantity and schedule data preparation.
- Documentation and model-management helpers.
- Future data exchange utilities, including IFC-related workflows where technically justified.

### Out of scope for the initial phase
- Replacing Autodesk Revit, Dynamo, or established BIM authoring platforms.
- Claiming certification against buildingSMART standards.
- Providing a complete BIM execution plan or project information-management platform.
- Modifying production models without explicit, documented user action.
- Claiming support for Revit releases that have not been tested.

## 5. Design principles

1. **Practicality:** solve a defined workflow problem with measurable value.
2. **Transparency:** make assumptions, limitations, and outputs explicit.
3. **Non-destructive by default:** inspection tools should not modify the model.
4. **Traceability:** outputs should identify the element and check that produced a result.
5. **Interoperability:** prefer stable identifiers and documented data structures over localized display names where possible.
6. **Maintainability:** use small modules, clear interfaces, and focused tests.
7. **Evidence-based compatibility:** publish test evidence for each supported environment.

## 6. Intended users

- BIM modelers and coordinators.
- Revit and Dynamo developers.
- BIM managers and information managers.
- Researchers and educators working with BIM automation.

## 7. Technology direction

Initial platform:
- Autodesk Revit API.
- Dynamo.
- Python with CPython 3 in Dynamo.
- Git and GitHub for version control and collaboration.

Potential future technologies, subject to separate technical evaluation:
- IFC processing libraries.
- .NET add-ins for workflows that exceed Dynamo's practical limits.
- Automated test fixtures and static analysis.

## 8. Success criteria

A module is considered ready for a stable release when it has:
- A clearly stated use case and scope.
- Documented inputs, outputs, and failure conditions.
- Reproducible validation in its declared environment.
- User documentation and examples.
- No known critical defects left unresolved.
- A versioned release note and traceable source history.

## 9. Governance

The project is maintained in the public GitHub repository. Changes should be proposed through issues and pull requests. Maintainers review scope, quality, documentation, and compatibility evidence before merging.

## 10. Current status

The repository is in its foundation/prototype phase. Parameter Checker is an initial prototype and is not yet declared production-ready. The roadmap and validation records are living documents.
