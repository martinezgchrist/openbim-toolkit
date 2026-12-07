# Linked Model Toolkit

A Dynamo CPython 3 routine set for inspecting Revit link instances, extracting linked element data, mapping identifiers, and measuring basic geometry-derived quantities.

## Routines

| Script | Purpose | Main output |
|---|---|---|
| `linked_model_data_extractor.py` | Extract element identity, category, type and exposed instance parameters; optionally type parameters | Element records and parameter dictionaries |
| `linked_element_id_mapper.py` | Build a host-link-to-linked-element identifier map | Host link instance ID/UniqueId, linked ElementId/UniqueId and cross-reference key |
| `linked_model_geometry_quantities.py` | Inspect solids, curve locations and bounding boxes | Solid count, volume, surface area, curve length and category totals |

## Dynamo inputs

All scripts accept a Revit Link Instance or a list of instances in `IN[0]`. If `IN[0]` is null or omitted, the script searches for all link instances in the active host document.

- Data extractor: `IN[1]` optionally enables type-parameter extraction (default `False`).
- Geometry/quantities: `IN[1]` optionally includes non-visible geometry (default `False`).
- ID mapper: no additional input.

Use a Python Script node configured for CPython 3. Paste the full corresponding script into the node. The routines are read-only.

## Data coverage

The data extractor enumerates the parameters exposed through the Revit API for each linked element. It records parameter name, parameter ID, storage type, shared-parameter flag and GUID (when shared), value, display string and read errors.

This is broad parameter extraction, not a guarantee that every conceivable property is available. Revit link documents may be unavailable when links are unloaded or inaccessible. Some values depend on element type, category, worksharing, API exposure, and the source model. Parameters that reference other elements return IDs scoped to the linked document; resolve those IDs against that same linked document.

## Identifier strategy

A linked element's ElementId is not globally unique in the host model. The mapper therefore provides:
- Host link instance ElementId and UniqueId.
- Linked document title and path.
- Linked element ElementId and UniqueId.
- A composite cross-reference key: `host link instance UniqueId|linked element UniqueId`.

Rebuild the mapping after reloading or replacing a link. Do not use linked ElementId alone as a cross-model key.

## Quantity and geometry interpretation

- Solid volume and surface area are summed from Revit geometry solids.
- Location curve length is reported only when the element exposes a `LocationCurve`.
- Bounding-box corners are transformed to host-model coordinates.
- Geometry metrics and lengths are returned in Revit internal units. Convert them explicitly before reporting.
- These are raw geometry metrics, not discipline-specific certified quantities. The scripts do not apply deductions, opening rules, waste factors, phase filters, design options, measurement rules, or quantity classification standards.
- Geometry may be absent, symbolic, non-solid, or unavailable for some categories and families.

## Limitations and safety

- Target: Revit 2024-2026 with Dynamo CPython 3; integration validation is pending.
- No script modifies the host or linked model.
- Only loaded, accessible link documents can be inspected.
- Large models can produce large outputs and long execution times. Start with one link instance or a filtered test model.
- Do not publish client models, confidential parameter values, file paths, or proprietary project information in public issue reports.
- Test on copies of non-confidential models before production use.

See [Validation Log](../../../docs/VALIDATION_LOG.md) for evidence requirements.
