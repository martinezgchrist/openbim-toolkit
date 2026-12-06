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
#   ERROR   A check could not be completed; see the record's "error".
#
# Notes:
# - LookupParameter uses localized names and may return an ambiguous match.
# - Double values are returned in Revit internal units.
# - The script is read-only. Validate it in a disposable model first.

import clr

clr.AddReference("RevitAPI")
from Autodesk.Revit.DB import StorageType


def as_list(value):
    """Normalize a Dynamo input to a list without splitting strings."""
    if value is None:
        return []
    if isinstance(value, (list, tuple)):
        return list(value)
    return [value]


def get_element_id(element):
    """Return an element id across API builds exposing Value or IntegerValue."""
    element_id = element.Id
    if hasattr(element_id, "Value"):
        return str(element_id.Value)
    return str(element_id.IntegerValue)


def get_referenced_id(parameter):
    """Return an ElementId-backed parameter value across API builds."""
    element_id = parameter.AsElementId()
    if hasattr(element_id, "Value"):
        return str(element_id.Value)
    return str(element_id.IntegerValue)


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
        return get_referenced_id(parameter)

    return parameter.AsValueString()


def inspect_parameter(element, parameter_name):
    """Return one audit record for an element/parameter pair."""
    record = {
        "element_id": None,
        "parameter": parameter_name,
        "status": "ERROR",
        "value": None,
        "error": None
    }

    try:
        record["element_id"] = get_element_id(element)
        parameter = element.LookupParameter(parameter_name)

        if parameter is None:
            record["status"] = "MISSING"
            return record

        value = read_parameter_value(parameter)

        if value is None or (isinstance(value, str) and not value.strip()):
            record["status"] = "EMPTY"
        else:
            record["status"] = "OK"
            record["value"] = value

    except Exception as exception:
        record["error"] = "{}: {}".format(
            type(exception).__name__, str(exception)
        )

    return record


raw_elements = as_list(IN[0])
raw_parameter_names = as_list(IN[1])

elements = []
skipped_elements = 0

for item in raw_elements:
    if item is None:
        skipped_elements += 1
        continue
    try:
        unwrapped = UnwrapElement(item)
        if unwrapped is None:
            skipped_elements += 1
        else:
            elements.append(unwrapped)
    except Exception:
        skipped_elements += 1

parameter_names = []
invalid_parameter_inputs = 0

for name in raw_parameter_names:
    if isinstance(name, str) and name.strip():
        parameter_names.append(name.strip())
    else:
        invalid_parameter_inputs += 1

results = []

for element in elements:
    for parameter_name in parameter_names:
        results.append(inspect_parameter(element, parameter_name))

summary = {
    "total_checks": len(results),
    "ok": sum(1 for item in results if item["status"] == "OK"),
    "empty": sum(1 for item in results if item["status"] == "EMPTY"),
    "missing": sum(1 for item in results if item["status"] == "MISSING"),
    "errors": sum(1 for item in results if item["status"] == "ERROR"),
    "skipped_elements": skipped_elements,
    "invalid_parameter_inputs": invalid_parameter_inputs
}

OUT = {
    "results": results,
    "summary": summary
}
