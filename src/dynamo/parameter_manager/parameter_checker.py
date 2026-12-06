# OpenBIM Toolkit
# Module: Parameter Checker
# Target: Revit 2024-2026 (validation pending)
# Dynamo Python engine: CPython 3
#
# Inputs:
#   IN[0] - Revit element or list of Revit elements
#   IN[1] - Parameter name or list of parameter names
#
# Output:
#   OUT - dictionary with "results" and "summary"
#
# Status:
#   OK      Parameter exists and has a value (numeric zero is valid).
#   EMPTY   Parameter exists but has no value or an empty string.
#   MISSING LookupParameter did not find the parameter.
#
# Notes:
# - LookupParameter uses localized names and may return an ambiguous match.
# - Double values are returned in Revit internal units.
# - Validate this prototype in a disposable model before production use.

import clr

clr.AddReference("RevitAPI")
from Autodesk.Revit.DB import StorageType


def as_list(value):
    """Normalize a Dynamo input to a list."""
    if value is None:
        return []
    if isinstance(value, (list, tuple)):
        return list(value)
    return [value]


def read_parameter_value(parameter):
    """Read a parameter while preserving valid numeric zero values."""
    if not parameter.HasValue:
        return None

    storage_type = parameter.StorageType

    if storage_type == StorageType.String:
        return parameter.AsString()

    if storage_type == StorageType.Integer:
        return parameter.AsInteger()

    if storage_type == StorageType.Double:
        return parameter.AsDouble()

    if storage_type == StorageType.ElementId:
        return str(parameter.AsElementId().Value)

    return parameter.AsValueString()


def inspect_parameter(element, parameter_name):
    """Return one audit record for an element/parameter pair."""
    record = {
        "element_id": str(element.Id.Value),
        "parameter": parameter_name,
        "status": "MISSING",
        "value": None
    }

    parameter = element.LookupParameter(parameter_name)
    if parameter is None:
        return record

    value = read_parameter_value(parameter)

    if value is None or (isinstance(value, str) and not value.strip()):
        record["status"] = "EMPTY"
    else:
        record["status"] = "OK"
        record["value"] = value

    return record


raw_elements = as_list(IN[0])
raw_parameter_names = as_list(IN[1])

elements = [
    UnwrapElement(item)
    for item in raw_elements
    if item is not None
]

parameter_names = [
    name.strip()
    for name in raw_parameter_names
    if isinstance(name, str) and name.strip()
]

results = []

for element in elements:
    if element is None:
        continue
    for parameter_name in parameter_names:
        results.append(inspect_parameter(element, parameter_name))

summary = {
    "total_checks": len(results),
    "ok": sum(1 for item in results if item["status"] == "OK"),
    "empty": sum(1 for item in results if item["status"] == "EMPTY"),
    "missing": sum(1 for item in results if item["status"] == "MISSING")
}

OUT = {
    "results": results,
    "summary": summary
}
