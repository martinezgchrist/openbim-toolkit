# OpenBIM Toolkit - Linked Element ID Mapper
# Dynamo CPython 3 | Revit 2024-2026 target (integration validation pending)
#
# IN[0]: Revit Link Instance, or list. None = all loaded link instances.
# OUT: stable cross-reference fields for linked elements.
#
# Important: linked ElementId values are scoped to the linked document.
# Use the host link instance identity together with linked UniqueId.

import clr
clr.AddReference("RevitServices")
from RevitServices.Persistence import DocumentManager

doc = DocumentManager.Instance.CurrentDBDocument

clr.AddReference("RevitAPI")
from Autodesk.Revit.DB import FilteredElementCollector, RevitLinkInstance



def as_list(value):
    if value is None:
        return []
    if isinstance(value, (list, tuple)):
        return list(value)
    return [value]


def id_text(element_id):
    if element_id is None:
        return None
    return str(element_id.Value) if hasattr(element_id, "Value") else str(element_id.IntegerValue)


raw_links = as_list(IN[0]) if len(IN) > 0 and IN[0] is not None else []
if not raw_links:
    raw_links = list(FilteredElementCollector(doc).OfClass(RevitLinkInstance))

mapping = []
link_status = []

for raw in raw_links:
    try:
        link = UnwrapElement(raw)
        if not isinstance(link, RevitLinkInstance):
            continue
        link_doc = link.GetLinkDocument()
        if link_doc is None:
            link_status.append({
                "host_link_instance_id": id_text(link.Id),
                "status": "UNLOADED_OR_UNAVAILABLE"
            })
            continue

        transform = link.GetTotalTransform()
        for element in FilteredElementCollector(link_doc).WhereElementIsNotElementType():
            category = element.Category
            mapping.append({
                "host_document_title": doc.Title,
                "host_link_instance_id": id_text(link.Id),
                "host_link_instance_unique_id": link.UniqueId,
                "linked_document_title": link_doc.Title,
                "linked_document_path": link_doc.PathName,
                "linked_element_id": id_text(element.Id),
                "linked_element_unique_id": element.UniqueId,
                "category": category.Name if category else None,
                "cross_reference_key": "{}|{}".format(link.UniqueId, element.UniqueId),
                "link_origin_host_internal": {
                    "x": transform.Origin.X,
                    "y": transform.Origin.Y,
                    "z": transform.Origin.Z
                }
            })

        link_status.append({
            "host_link_instance_id": id_text(link.Id),
            "linked_document_title": link_doc.Title,
            "status": "LOADED"
        })
    except Exception as ex:
        link_status.append({"status": "ERROR", "error": str(ex)})

OUT = {
    "link_status": link_status,
    "mapping_count": len(mapping),
    "mapping": mapping,
    "key_note": "The cross_reference_key combines the host link instance UniqueId and linked element UniqueId. Rebuild the mapping after link reloads or document changes."
}
