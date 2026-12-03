"""S(M)、P(M)、V(M)、G(M) を、BREP のファイルと交換のファイル（JSON）に書く。

xcaf_writer/payload.py が、この形を読む。形を変えるときは PAYLOAD_VERSION を上げる。
"""

import json
from pathlib import Path

from ..pmi.feature import is_pmi, is_saved_view
from ..pmi.gvp import update_gvp
from ..pmi.vocabulary import PAYLOAD_VERSION, split_element_name

PAYLOAD_NAME = "payload.json"


def write_payload(document, solid_objects, directory):
    """交換のファイルを directory に書き、そのパスを返す。

    GVP は、書き出す時点の Shape から計算し直す。書き出す形状と GVP を一致させるためである。
    """
    directory = Path(directory)
    solids = [solid_entry(document_object, index, directory) for index, document_object in enumerate(solid_objects)]
    pmi_objects = [document_object for document_object in document.Objects if is_pmi(document_object)]
    views = [document_object for document_object in document.Objects if is_saved_view(document_object)]
    payload = {
        "version": PAYLOAD_VERSION,
        "solids": solids,
        "pmi": [pmi_entry(document_object, solid_objects) for document_object in pmi_objects],
        "views": [view_entry(document_object, solid_objects) for document_object in views],
    }
    path = directory / PAYLOAD_NAME
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    return path


def solid_entry(document_object, index, directory):
    brep_name = f"solid_{index}.brep"
    document_object.Shape.exportBrep(str(directory / brep_name))
    return {"name": document_object.Name, "label": document_object.Label, "brep": brep_name, "gvp": update_gvp(document_object)}


def pmi_entry(document_object, solid_objects):
    entry = {
        "name": document_object.Name,
        "label": document_object.Label,
        "type": document_object.PmiType,
        "references": references_entry(document_object.References, solid_objects),
        "annotation": {
            "origin": vector(document_object.AnnotationOrigin),
            "normal": vector(document_object.AnnotationNormal),
            "x_direction": vector(document_object.AnnotationXDirection),
            "text_position": vector(document_object.TextPosition),
        },
    }
    VALUE_ENTRIES[document_object.PmiType](document_object, entry, solid_objects)
    return entry


def dimension_values(document_object, entry, solid_objects):
    entry["second_references"] = references_entry(document_object.SecondReferences, solid_objects)
    entry["dimension"] = {
        "kind": document_object.DimensionKind,
        "nominal": document_object.NominalValue,
        "upper_deviation": document_object.UpperDeviation,
        "lower_deviation": document_object.LowerDeviation,
        "tolerance_class": document_object.ToleranceClass,
    }


def tolerance_values(document_object, entry, solid_objects):
    entry["geometric_tolerance"] = {
        "characteristic": document_object.Characteristic,
        "value": document_object.ToleranceValue,
        "diameter_zone": document_object.DiameterZone,
        "datum_references": list(document_object.DatumReferences),
    }


def datum_values(document_object, entry, solid_objects):
    entry["datum"] = {"letter": document_object.DatumLetter}


VALUE_ENTRIES = {
    "dimension": dimension_values,
    "geometric_tolerance": tolerance_values,
    "datum": datum_values,
}


def view_entry(document_object, solid_objects):
    return {
        "name": document_object.Name,
        "label": document_object.Label,
        "projection": document_object.Projection,
        "position": vector(document_object.CameraPosition),
        "direction": vector(document_object.ViewDirection),
        "up": vector(document_object.UpDirection),
        "window": [document_object.WindowWidth, document_object.WindowHeight],
        "pmi": [pmi.Name for pmi in document_object.PmiObjects],
        "solids": [solid_index(solid, solid_objects) for solid in document_object.Solids],
    }


def references_entry(links, solid_objects):
    """PropertyLinkSubList の値を、{"solid", "element", "index"} の並びにする。"""
    entries = []
    for document_object, names in links:
        for name in names:
            element, index = split_element_name(name)
            entries.append({"solid": solid_index(document_object, solid_objects), "element": element, "index": index})
    return entries


def solid_index(document_object, solid_objects):
    if document_object not in solid_objects:
        raise ValueError(f"立体 {document_object.Label} は、書き出す立体の一覧にない。PMI とビューが指す立体は、全て一覧に入れる。")
    return solid_objects.index(document_object)


def vector(value):
    return [value.x, value.y, value.z]
