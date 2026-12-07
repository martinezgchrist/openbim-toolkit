# OpenBIM Toolkit - Linked Model Geometry and Quantity Extractor
# Dynamo CPython 3 | Revit 2024-2026 target (integration validation pending)
#
# IN[0]: Revit Link Instance, or list. None = all loaded link instances.
# IN[1]: Include non-visible geometry (bool, optional; default False).
#
# OUT: per-element solid volume/area, curve length, transformed bounding box,
#      IDs, and category totals. Read-only.

import clr
clr.AddReference("RevitServices")
from RevitServices.Persistence import DocumentManager

doc = DocumentManager.Instance.CurrentDBDocument

clr.AddReference("RevitAPI")
from Autodesk.Revit.DB import (
    FilteredElementCollector, RevitLinkInstance, Options,
    ViewDetailLevel, Solid, GeometryInstance, LocationCurve
)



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


def transform_point(transform, point):
    p = transform.OfPoint(point)
    return {"x": p.X, "y": p.Y, "z": p.Z}


def bbox_record(element, transform):
    try:
        box = element.get_BoundingBox(None)
        if box is None:
            return None
        corners = []
        for x in (box.Min.X, box.Max.X):
            for y in (box.Min.Y, box.Max.Y):
                for z in (box.Min.Z, box.Max.Z):
                    from Autodesk.Revit.DB import XYZ
                    corners.append(transform_point(transform, XYZ(x, y, z)))
        return {
            "corners_host_coordinates_internal_units": corners,
            "min_host_internal": {
                "x": min(p["x"] for p in corners),
                "y": min(p["y"] for p in corners),
                "z": min(p["z"] for p in corners)
            },
            "max_host_internal": {
                "x": max(p["x"] for p in corners),
                "y": max(p["y"] for p in corners),
                "z": max(p["z"] for p in corners)
            }
        }
    except Exception:
        return None


def collect_solids(geometry):
    solids = []
    for item in geometry:
        if isinstance(item, Solid):
            try:
                if item.Faces.Size > 0 and item.Volume > 0:
                    solids.append(item)
            except Exception:
                pass
        elif isinstance(item, GeometryInstance):
            try:
                solids.extend(collect_solids(item.GetInstanceGeometry()))
            except Exception:
                pass
    return solids


raw_links = as_list(IN[0]) if len(IN) > 0 and IN[0] is not None else []
if not raw_links:
    raw_links = list(FilteredElementCollector(doc).OfClass(RevitLinkInstance))

include_non_visible = bool(IN[1]) if len(IN) > 1 and IN[1] is not None else False
options = Options()
options.DetailLevel = ViewDetailLevel.Fine
options.IncludeNonVisibleObjects = include_non_visible
options.ComputeReferences = False

records = []
category_totals = {}

for raw_link in raw_links:
    try:
        link = UnwrapElement(raw_link)
        if not isinstance(link, RevitLinkInstance):
            continue
        link_doc = link.GetLinkDocument()
        if link_doc is None:
            continue

        link_transform = link.GetTotalTransform()
        elements = FilteredElementCollector(link_doc).WhereElementIsNotElementType()

        for element in elements:
            category = element.Category
            category_name = category.Name if category else "Uncategorized"
            volume = 0.0
            surface_area = 0.0
            solid_count = 0
            geometry_error = None

            try:
                geometry = element.get_Geometry(options)
                if geometry is not None:
                    solids = collect_solids(geometry)
                    solid_count = len(solids)
                    volume = sum(s.Volume for s in solids)
                    surface_area = sum(s.SurfaceArea for s in solids)
            except Exception as ex:
                geometry_error = "{}: {}".format(type(ex).__name__, str(ex))

            curve_length = None
            try:
                if isinstance(element.Location, LocationCurve):
                    curve_length = element.Location.Curve.Length
            except Exception:
                pass

            record = {
                "host_link_instance_id": id_text(link.Id),
                "link_document_title": link_doc.Title,
                "linked_element_id": id_text(element.Id),
                "linked_element_unique_id": element.UniqueId,
                "category": category_name,
                "solid_count": solid_count,
                "volume_internal_units_cubic": volume,
                "surface_area_internal_units_squared": surface_area,
                "location_curve_length_internal_units": curve_length,
                "bounding_box_host_coordinates": bbox_record(element, link_transform),
                "geometry_error": geometry_error
            }
            records.append(record)

            if category_name not in category_totals:
                category_totals[category_name] = {
                    "element_count": 0,
                    "volume_internal_units_cubic": 0.0,
                    "surface_area_internal_units_squared": 0.0
                }
            category_totals[category_name]["element_count"] += 1
            category_totals[category_name]["volume_internal_units_cubic"] += volume
            category_totals[category_name]["surface_area_internal_units_squared"] += surface_area

    except Exception:
        pass

OUT = {
    "element_count": len(records),
    "records": records,
    "category_totals": category_totals,
    "unit_note": "Geometry metrics and curve lengths are in Revit internal units. Convert explicitly before issuing quantities.",
    "method_note": "Solid volume and surface area are geometry-derived. Curve length is reported only for elements with LocationCurve. No category-specific deductions, openings, waste factors, or measurement rules are applied."
}
