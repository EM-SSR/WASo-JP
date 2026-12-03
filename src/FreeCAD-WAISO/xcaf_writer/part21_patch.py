"""STEPCAFControl_Writer が書いた STEP のファイルのテキストを、書いた後で書き換える。

STEP は ISO 10303（Standard for the Exchange of Product model data）で、AP242 はその応用規格 242（ISO 10303-242）である。
PMI は製品と製造の情報（Product and Manufacturing Information）である。

OCCT（Open CASCADE Technology）7.8.1 の STEPCAFControl_Writer は、保存したビューを STEP に書かない。
2026-11-24 に GitHub で確かめた OCCT のユーザーガイド（dox/user_guides/step/step.md）にも、
「Saved Views are not exported by OCCT.」とある。
そのため、このモジュールが、保存したビューの実体を足す。形は、CAx-IF（CAx Implementor Forum）の
PMI の推奨手順（版 4.1）の 9.4 節による。OCCT は、この形の読み込みを 9.4.1〜9.4.4 節に従って作った。
STEPCAFControl_Writer は、PMI の検証用のプロパティー（推奨手順の 10 章）も書かない。
このモジュールは、pmi_validation.py の関数で、その実体も足す。

足すときの規則は、次のとおりである。
- 実体の番号は、ファイルにある最大の番号の次から付ける。
- 推奨手順の model_geometric_view は、足さない。理由は、ファイルのスキーマに、この実体がないことである。
  model_geometric_view は AP242 の第 2 版で入った。OCCT 7.8.1 は、FILE_SCHEMA を AP242 の第 1 版にする。
  推奨手順 9.4.2 節は、model_geometric_view がないとき、ビューの名前を camera_model_d3 の名前から読むように
  求める。そのため、ビューの名前はカメラに書く。

直すときの規則は、次のとおりである。
- RUNOUT_ZONE_DEFINITION：OCCT 7.8.1 は、公差域の種類（直径）を持つ幾何公差に、
  属性 orientation のない RUNOUT_ZONE_DEFINITION を書く。推奨手順 6.9.2 節の図 51 は、
  RUNOUT_ZONE_DEFINITION を振れ公差だけに使い、orientation に RUNOUT_ZONE_ORIENTATION を入れる。
  振れ公差では orientation を足す。ほかの幾何公差では、RUNOUT_ZONE_DEFINITION を消す。
  RUNOUT_ZONE_DEFINITION だけが参照していた RUNOUT_ZONE_ORIENTATION も消す。その角度の値は、
  ほかの実体が参照しないときに消す。公差域は TOLERANCE_ZONE に残る。
- 幾何公差の外部の写像：ISO 10303-21 の内部の写像は、実体を 1 個の型の名前と全ての属性で書く形である。
  外部の写像は、型ごとに、型の名前と属性を括弧の中に並べる形である。
  OCCT 7.8.1 は、データムを参照する幾何公差を、外部の写像の複合の実体で書く。
  推奨手順 6.9.7 節の例は、POSITION_TOLERANCE に修飾子を付けた形である。POSITION_TOLERANCE は
  GEOMETRIC_TOLERANCE の下位の型なので、複合の実体が必要である。PERPENDICULARITY_TOLERANCE のような
  GEOMETRIC_TOLERANCE_WITH_DATUM_REFERENCE の下位の型では、3 個の型は 1 個の型にまとまる。
  ISO 10303-21 は、そのような実体を内部の写像で書くことを求める。
  SFA（米国国立標準技術研究所の STEP File Analyzer and Viewer）5.54 も、外部の写像に警告を出す。
"""

import math
from pathlib import Path

from .part21_text import (
    Part21File,
    decode_string,
    encode_string,
    entity_type,
    partial_types,
    real,
    reals,
    reference,
    references,
    references_list,
    split_parameters,
)
from .pmi_validation import add_pmi_validation_properties

# ISO 10303-242 の第 1 版で、GEOMETRIC_TOLERANCE_WITH_DATUM_REFERENCE の下位の型である幾何公差。
DATUM_REFERENCED_TOLERANCES = {
    "ANGULARITY_TOLERANCE", "CIRCULAR_RUNOUT_TOLERANCE", "COAXIALITY_TOLERANCE", "CONCENTRICITY_TOLERANCE",
    "PARALLELISM_TOLERANCE", "PERPENDICULARITY_TOLERANCE", "SYMMETRY_TOLERANCE", "TOTAL_RUNOUT_TOLERANCE",
}
RUNOUT_TOLERANCES = {"CIRCULAR_RUNOUT_TOLERANCE", "TOTAL_RUNOUT_TOLERANCE"}
TOLERANCE_SUPERTYPES = ("GEOMETRIC_TOLERANCE", "GEOMETRIC_TOLERANCE_WITH_DATUM_REFERENCE")

PROJECTION_TYPES = {"parallel": ".PARALLEL.", "central": ".CENTRAL."}

NULL_STYLE = "PRESENTATION_STYLE_ASSIGNMENT((NULL_STYLE(.NULL.)))"


def patch_step_file(path, saved_views, pmi_validation):
    """STEP のファイルを直し、保存したビューと PMI の検証用のプロパティーを足して、書き直す。直した数と足した数を返す。

    saved_views の要素は、views.py の saved_view_specs が作る辞書である。
    pmi_validation は、pmi_validation.py の pmi_validation_specs が作る辞書である。
    """
    step_file = Part21File(Path(path).read_text(encoding="utf-8"))
    result = {
        "runout_zones": fix_runout_zones(step_file),
        "internal_mappings": fix_tolerance_mappings(step_file),
        "saved_views": add_saved_views(step_file, saved_views),
        "pmi_validation": add_pmi_validation_properties(step_file, pmi_validation),
    }
    Path(path).write_text(step_file.text(), encoding="utf-8")
    return result


# ここから後は、属性を直す関数である。


def fix_runout_zones(step_file):
    """属性の足りない RUNOUT_ZONE_DEFINITION を直す。足した orientation の数と、消した数を返す。"""
    counts = {"orientation_added": 0, "removed": 0}
    for number in step_file.numbers_of("RUNOUT_ZONE_DEFINITION"):
        parameters = split_parameters(step_file.records[number])
        if len(parameters) == 3:
            continue
        orientation = unused_orientation_after(step_file, number)
        if is_runout_zone(step_file, parameters[0]):
            step_file.records[number] = f"RUNOUT_ZONE_DEFINITION({parameters[0]},{parameters[1]},{reference(orientation)})"
            counts["orientation_added"] += 1
        else:
            remove_runout_zone(step_file, number, orientation)
            counts["removed"] += 1
    return counts


def unused_orientation_after(step_file, number):
    """number より後で、どの実体も参照しない最初の RUNOUT_ZONE_ORIENTATION の番号を返す。

    OCCT 7.8.1 は、RUNOUT_ZONE_DEFINITION のすぐ後に、その orientation を書く。
    """
    used = referenced_numbers(step_file)
    for candidate in step_file.numbers_of("RUNOUT_ZONE_ORIENTATION"):
        if candidate > number and candidate not in used:
            return candidate
    raise ValueError(f"#{number} の RUNOUT_ZONE_DEFINITION に当たる RUNOUT_ZONE_ORIENTATION がない。")


def is_runout_zone(step_file, zone_reference):
    """TOLERANCE_ZONE が指す幾何公差に、振れ公差があるかを返す。"""
    zone = split_parameters(step_file.records[int(zone_reference.lstrip("#"))])
    tolerances = references(zone[4])
    return any(RUNOUT_TOLERANCES & set(type_names(step_file.records[tolerance])) for tolerance in tolerances)


def remove_runout_zone(step_file, number, orientation):
    """RUNOUT_ZONE_DEFINITION と orientation を消す。角度は、ほかの実体が参照しないときだけ消す。"""
    angle = references(step_file.records[orientation])
    del step_file.records[number]
    del step_file.records[orientation]
    used = referenced_numbers(step_file)
    for candidate in angle - used:
        del step_file.records[candidate]


def fix_tolerance_mappings(step_file):
    """幾何公差の複合の実体のうち、1 個の型にまとまる実体を、内部の写像にする。直した数を返す。"""
    fixed = 0
    for number, body in list(step_file.records.items()):
        internal = internal_mapping(body)
        if internal is not None:
            step_file.records[number] = internal
            fixed += 1
    return fixed


def internal_mapping(body):
    """内部の写像の本体を返す。内部の写像にしない実体では、None を返す。

    内部の写像にするのは、3 個の型からなる複合の実体である。2 個は GEOMETRIC_TOLERANCE と
    GEOMETRIC_TOLERANCE_WITH_DATUM_REFERENCE で、1 個は属性のない下位の型である。

    内部の写像では、属性を上位の型から下位の型の順に並べる。
    """
    if not body.startswith("("):
        return None
    parts = dict(partial_types(body))
    leaves = set(parts) - set(TOLERANCE_SUPERTYPES)
    if len(parts) != 3 or len(leaves) != 1 or not set(TOLERANCE_SUPERTYPES) <= set(parts):
        return None
    leaf = leaves.pop()
    if leaf not in DATUM_REFERENCED_TOLERANCES or parts[leaf]:
        return None
    attributes = parts[TOLERANCE_SUPERTYPES[0]] + parts[TOLERANCE_SUPERTYPES[1]]
    return f"{leaf}({','.join(attributes)})"


# ここから後は、実体を足す関数である。


def add_saved_views(step_file, saved_views):
    """保存したビューごとに、推奨手順 9.4 節が定める実体を足す。足した CAMERA_MODEL_D3 の数を返す。"""
    callouts = named_entities(step_file, "DRAUGHTING_CALLOUT")
    global_model = global_draughting_model(step_file)
    for view in saved_views:
        add_saved_view(step_file, view, callouts, global_model)
    return len(saved_views)


def add_saved_view(step_file, view, callouts, global_model):
    """1 個のビューの実体を足し、DRAUGHTING_MODEL の番号を返す。

    足す実体は、カメラ、立体の表示、DRAUGHTING_MODEL、全体の DRAUGHTING_MODEL との関係である。
    DRAUGHTING_MODEL は、カメラ、立体の表示、ビューに出す PMI の DRAUGHTING_CALLOUT を持つ。

    推奨手順 9.4.2.5 節は、DRAUGHTING_CALLOUT か ANNOTATION_PLANE を DRAUGHTING_MODEL に入れることを許す。
    ここでは、ビューに出す PMI の DRAUGHTING_CALLOUT を入れる。ANNOTATION_PLANE を入れると、
    その平面の全ての注記がビューに入るからである。
    """
    camera = add_camera(step_file, view)
    shown = [item for representation in view["representations"] for item in add_shown_shape(step_file, representation)]
    annotations = [callouts[name] for name in view["pmi"]]
    items = references_list([camera] + shown + annotations)
    context = representation_context(step_file, view["representations"] + [global_model])
    draughting_model = step_file.add(f"DRAUGHTING_MODEL({encode_string(view['name'])},{items},{context})")
    if global_model is not None:
        relation = f"MECHANICAL_DESIGN_AND_DRAUGHTING_RELATIONSHIP('',$,{reference(draughting_model)},{reference(global_model)})"
        step_file.add(relation)
    return draughting_model


def add_camera(step_file, view):
    """推奨手順 9.4.2.6 節の CAMERA_MODEL_D3 を足し、その番号を返す。

    ビューの基準の座標系は、原点をカメラの位置にし、z 軸を見る向きに、y 軸を上の向きにする。
    投影の点は、その座標系の原点である。窓（PLANAR_BOX）の座標系は回さない。窓の中心は (0, 0) に置く。
    そのため、PLANAR_BOX の座標系の原点（窓の左下の角）は (-幅 / 2, -高さ / 2) である。窓は、ビューの平面に置く。
    窓の座標系の AXIS2_PLACEMENT_3D は、NIST（米国国立標準技術研究所）の試験のファイル（nist_ctc_01_asme1_ap242-e1）の形である。
    窓の座標系を AXIS2_PLACEMENT_2D で書いたファイルでは、SFA 5.54 はカメラを読めなかった。
    ビューは、前と後ろの平面で切らない。そのため、前と後ろの平面の距離には、ビューの平面までの距離を書く。
    """
    z_axis = unit(view["direction"])
    x_axis = unit(cross(view["up"], z_axis))
    placement = add_placement(step_file, view["position"], z_axis, x_axis)
    origin = step_file.add(f"CARTESIAN_POINT('',{reals((0, 0, 0))})")
    width, height = view["window"]
    corner = (-width / 2, -height / 2, view["view_plane_distance"])
    window_placement = add_placement(step_file, corner, (0, 0, 1), (1, 0, 0))
    window = step_file.add(f"PLANAR_BOX('',{real(width)},{real(height)},{reference(window_placement)})")
    distance = real(view["view_plane_distance"])
    volume = step_file.add(
        f"VIEW_VOLUME({PROJECTION_TYPES[view['projection']]},{reference(origin)},{distance},{distance},.F.,"
        f"{distance},.F.,.F.,{reference(window)})"
    )
    return step_file.add(f"CAMERA_MODEL_D3({encode_string(view['name'])},{reference(placement)},{reference(volume)})")


def add_placement(step_file, location, z_axis, x_axis):
    point = step_file.add(f"CARTESIAN_POINT('',{reals(location)})")
    axis = step_file.add(f"DIRECTION('',{reals(z_axis)})")
    reference_direction = step_file.add(f"DIRECTION('',{reals(x_axis)})")
    return step_file.add(f"AXIS2_PLACEMENT_3D('',{reference(point)},{reference(axis)},{reference(reference_direction)})")


def add_shown_shape(step_file, representation):
    """推奨手順 9.4.2.1 節の MAPPED_ITEM と、NULL_STYLE の STYLED_ITEM を足し、2 個の番号を返す。

    REPRESENTATION_MAP の原点と MAPPED_ITEM の先には、同じ AXIS2_PLACEMENT_3D を使う。
    この AXIS2_PLACEMENT_3D は、形状の表現が持つ座標系である。
    そのため、MAPPED_ITEM の変換は恒等の変換になる。
    """
    origin = representation_placement(step_file, representation)
    mapping = step_file.add(f"REPRESENTATION_MAP({reference(origin)},{reference(representation)})")
    mapped_item = step_file.add(f"MAPPED_ITEM('',{reference(mapping)},{reference(origin)})")
    style = step_file.add(NULL_STYLE)
    styled_item = step_file.add(f"STYLED_ITEM('',({reference(style)}),{reference(mapped_item)})")
    return [styled_item, mapped_item]


def representation_placement(step_file, representation):
    items = references(split_parameters(step_file.records[representation])[1])
    for item in sorted(items):
        if entity_type(step_file.records[item]) == "AXIS2_PLACEMENT_3D":
            return item
    raise ValueError(f"#{representation} の形状の表現に、AXIS2_PLACEMENT_3D がない。")


# ここから後は、ファイルの中を探す関数である。


def named_entities(step_file, type_name):
    """型が type_name の実体の、名前から番号を引く辞書を返す。"""
    entities = {}
    for number in step_file.numbers_of(type_name):
        entities[decode_string(split_parameters(step_file.records[number])[0])] = number
    return entities


def global_draughting_model(step_file):
    """名前が空の DRAUGHTING_MODEL の番号を返す。ないときは None を返す。

    名前が空の DRAUGHTING_MODEL は、推奨手順 9.4.4 節が「全体の DRAUGHTING_MODEL」と呼ぶものである。
    """
    return named_entities(step_file, "DRAUGHTING_MODEL").get("")


def representation_context(step_file, representations):
    """並びの中で最初にある表現について、その文脈（GEOMETRIC_REPRESENTATION_CONTEXT）の参照を返す。

    推奨手順 9.4.2 節は、ビューの DRAUGHTING_MODEL に、形状の表現と同じ文脈を使うことを求める。
    """
    for representation in representations:
        if representation is not None:
            return split_parameters(step_file.records[representation])[2]
    raise ValueError("ビューに出す立体も PMI の表示もないので、ビューの文脈を決められない。")


def referenced_numbers(step_file):
    used = set()
    for body in step_file.records.values():
        used |= references(body)
    return used


def type_names(body):
    if body.startswith("("):
        return [name for name, _ in partial_types(body)]
    return [entity_type(body)]


def cross(first, second):
    return (
        first[1] * second[2] - first[2] * second[1],
        first[2] * second[0] - first[0] * second[2],
        first[0] * second[1] - first[1] * second[0],
    )


def unit(vector):
    length = math.sqrt(sum(component * component for component in vector))
    if length == 0:
        raise ValueError("ベクトルの長さが 0 である。ビューの向きの長さが 0 か、ビューの向きと上の向きが平行である。")
    return tuple(component / length for component in vector)
