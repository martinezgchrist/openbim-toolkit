# OpenBIM Toolkit - Linked Model Data Extractor
# Dynamo CPython 3 | Revit 2024-2026 target (integration validation pending)
#
# IN[0]: Revit Link Instance, or list of instances. If None, all loaded link
#        instances in the active host document are inspected.
# IN[1]: Include type parameters (bool, optional; default False).
#
# OUT: plain Python dictionaries/lists. No model changes are made.

import clr
clr.AddReference("RevitServices")
from RevitServices.Persistence import DocumentManager

doc = DocumentManager.Instance.CurrentDBDocument

clr.AddReference("RevitAPI")
from Autodesk.Revit.DB import (
    FilteredElementCollector, RevitLinkInstance, StorageType,
    ElementId
)

include_type_parameters = bool(IN[1]) if len(IN) > 1 and IN[1] is not None else False


def as_list(value):
    if value is None:
        return []
    if isinstance(value, (list, tuple)):
        return list(value)
    return [value]


def id_text(element_id):
    if element_id is None:
        return None
    if hasattr(element_id, "Value"):
        return str(element_id.Value)
    return str(element_id.IntegerValue)


def safe_text(value):
    try:
        return str(value) if value is not None else None
    except Exception:
        return None


def parameter_record(parameter):
    definition = parameter.Definition
    storage = safe_text(parameter.StorageType)
    record = {
        "name": safe_text(definition.Name) if definition else None,
        "parameter_id": id_text(parameter.Id),
        "storage_type": storage,
        "is_shared": bool(parameter.IsShared),
        "shared_guid": None,
        "has_value": bool(parameter.HasValue),
        "value": None,
        "value_as_string": None,
        "error": None
    }

    try:
        if parameter.IsShared:
            record["shared_guid"] = str(parameter.GUID)

        if parameter.HasValue:
            st = parameter.StorageType
            if st == StorageType.String:
                record["value"] = parameter.AsString()
            elif st == StorageType.Integer:
                record["value"] = parameter.AsInteger()
            elif st == StorageType.Double:
                # Raw internal value; ValueAsString is retained for display.
                record["value"] = parameter.AsDouble()
            elif st == StorageType.ElementId:
                record["value"] = id_text(parameter.AsElementId())
            else:
                record["value"] = parameter.AsValueString()

        record["value_as_string"] = parameter.AsValueString()
    except Exception as ex:
        record["error"] = "{}: {}".format(type(ex).__name__, str(ex))

    return record


def element_record(element, link_instance, link_doc):
    category = element.Category
    element_type = None
    try:
        element_type = link_doc.GetElement(element.GetTypeId())
    except Exception:
        pass

    params = []
    for parameter in element.Parameters:
        try:
            params.append(parameter_record(parameter))
        except Exception as ex:
            params.append({"error": "{}: {}".format(type(ex).__name__, str(ex))})

    return {
        "host_link_instance_id": id_text(link_instance.Id),
        "host_link_instance_unique_id": safe_text(link_instance.UniqueId),
        "link_document_title": safe_text(link_doc.Title),
        "linked_element_id": id_text(element.Id),
        "linked_element_unique_id": safe_text(element.UniqueId),
        "category": safe_text(category.Name) if category else None,
        "type_id": id_text(element.GetTypeId()),
        "type_name": safe_text(element_type.Name) if element_type else None,
        "family_name": safe_text(getattr(element_type, "FamilyName", None)) if element_type else None,
        "parameters": params
    }


raw_links = as_list(IN[0]) if len(IN) > 0 and IN[0] is not None else []
if not raw_links:
    raw_links = list(FilteredElementCollector(doc).OfClass(RevitLinkInstance))

links = []
for item in raw_links:
    try:
        link = UnwrapElement(item)
        if isinstance(link, RevitLinkInstance):
            links.append(link)
    except Exception:
        pass

records = []
link_summary = []

for link in links:
    link_doc = link.GetLinkDocument()
    if link_doc is None:
        link_summary.append({
            "host_link_instance_id": id_text(link.Id),
            "status": "UNLOADED_OR_UNAVAILABLE",
            "element_count": 0
        })
        continue

    collector = FilteredElementCollector(link_doc).WhereElementIsNotElementType()
    elements = list(collector)
    for element in elements:
        records.append(element_record(element, link, link_doc))

    if include_type_parameters:
        for element in elements:
            try:
                type_element = link_doc.GetElement(element.GetTypeId())
                if type_element is not None:
                    records.append({
                        "record_kind": "TYPE",
                        "host_link_instance_id": id_text(link.Id),
                        "host_link_instance_unique_id": safe_text(link.UniqueId),
                        "link_document_title": safe_text(link_doc.Title),
                        "linked_element_id": id_text(type_element.Id),
                        "linked_element_unique_id": safe_text(type_element.UniqueId),
                        "category": safe_text(type_element.Category.Name) if type_element.Category else None,
                        "type_id": id_text(type_element.Id),
                        "type_name": safe_text(type_element.Name),
                        "family_name": safe_text(getattr(type_element, "FamilyName", None)),
                        "parameters": [parameter_record(p) for p in type_element.Parameters]
                    })
            except Exception:
                pass

    link_summary.append({
        "host_link_instance_id": id_text(link.Id),
        "link_document_title": safe_text(link_doc.Title),
        "status": "LOADED",
        "element_count": len(elements)
    })

OUT = {
    "links": link_summary,
    "element_count": len(records),
    "records": records,
    "notes": [
        "Only parameters exposed by the Revit API on each linked element are extracted.",
        "Some parameter values may reference element IDs inside the linked document.",
        "Double values are raw Revit internal units; value_as_string is for display.",
        "Type parameter records may repeat for instances of the same type."
    ]
}
