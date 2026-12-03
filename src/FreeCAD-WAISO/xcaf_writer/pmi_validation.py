"""PMI の検証用のプロパティーを、書いた後の STEP のファイルに足す。

PMI は製品と製造の情報（Product and Manufacturing Information）である。STEP は ISO 10303
（Standard for the Exchange of Product model data）である。CAx-IF は CAx Implementor Forum である。
OCCT（Open CASCADE Technology）7.8.1 の STEPCAFControl_Writer は、PMI の検証用のプロパティーを書かない。

値は、交換のファイルにある FreeCAD のドキュメントの PMI とビューから数える。STEP の実体からは数えない。
検証用のプロパティーは、受け手が実体から数え直した値と、送り手の値を比べるためのものだからである。

足す検証用のプロパティーは、CAx-IF の PMI の推奨手順（版 4.1）の 10 章の、次のものである。

- 部品の水準（PRODUCT_DEFINITION_SHAPE に付ける）。INTEGER_REPRESENTATION_ITEM で書く。
  - 10.1.1.1 節：'number of semantic pmi elements'
  - 10.1.1.2 節の表 22：意味を持つ PMI の型ごとの 6 個の数。数が 0 の型も書く
  - 10.2.1.1 節：'number of annotations'
  - 10.2.1.2 節の表 28：'number of views'
- 幾何公差の水準（幾何公差の実体に付ける）。10.1.3.2 節の表 24 の 'datum references' を、
  DESCRIPTIVE_REPRESENTATION_ITEM で書く。データムがなければ値は 'none' である。

10.3 節に従い、同じモデルの要素に付ける検証用のプロパティーは、1 個の PROPERTY_DEFINITION と
REPRESENTATION にまとめる。REPRESENTATION の名前は空にする。
INTEGER_REPRESENTATION_ITEM の値は、10.1 節の注記に従い、末尾に小数点を付けて書く（例：4.）。
"""

from .part21_text import decode_string, encode_string, reference, references_list, split_parameters

PROPERTY_NAME = "pmi validation property"

# 表 22 の名前。アドオンは複合公差とデータムターゲットを作らないので、その 2 個の数は常に 0 である。
SEMANTIC_COUNT_NAMES = (
    "number of dimensional locations",
    "number of dimensional sizes",
    "number of geometric tolerances",
    "number of composite tolerances",
    "number of datums",
    "number of datum targets",
)


def pmi_validation_specs(payload, representations):
    """add_pmi_validation_properties に渡す値を、交換のファイルから作る。

    representations の i 番目の値は、i 番目の立体を表す STEP の形状の表現の番号である。
    PMI は、最初の参照が指す立体の部品に数える。
    """
    products = [
        dict(representation=representation, counts=product_counts(payload, index))
        for index, representation in enumerate(representations)
    ]
    tolerances = [
        dict(callout=pmi["name"], datum_references=datum_references_text(pmi["geometric_tolerance"]["datum_references"]))
        for pmi in payload["pmi"]
        if pmi["type"] == "geometric_tolerance"
    ]
    return dict(products=products, tolerances=tolerances)


def product_counts(payload, solid):
    """立体 solid の部品について、検証用のプロパティーの名前から数への辞書を返す。

    寸法は、第 2 の参照があれば位置の寸法、なければサイズの寸法である（dimtol.py の dimension_type）。
    データムは、文字ごとに 1 個と数える。STEPCAFControl_Writer は、名前が同じデータムを 1 個の DATUM に書くからである。
    アノテーションは、PMI ごとに 1 個である。アドオンは、全ての PMI に表示を付けるからである。
    ビューは、その立体を出すビューと、立体を指定しないビューである。
    """
    pmi_list = [pmi for pmi in payload["pmi"] if pmi["references"][0]["solid"] == solid]
    dimensions = [pmi for pmi in pmi_list if pmi["type"] == "dimension"]
    locations = sum(1 for pmi in dimensions if pmi.get("second_references"))
    letters = {pmi["datum"]["letter"] for pmi in pmi_list if pmi["type"] == "datum"}
    tolerances = sum(1 for pmi in pmi_list if pmi["type"] == "geometric_tolerance")
    semantic = dict(zip(SEMANTIC_COUNT_NAMES, (locations, len(dimensions) - locations, tolerances, 0, len(letters), 0)))
    views = sum(1 for view in payload["views"] if not view["solids"] or solid in view["solids"])
    return {
        "number of semantic pmi elements": len(pmi_list),
        **semantic,
        "number of annotations": len(pmi_list),
        "number of views": views,
    }


def datum_references_text(letters):
    """表 24 の値。データムの文字を、幾何公差の順にコンマでつなぐ。データムがなければ 'none' である。"""
    return ",".join(letters) or "none"


def add_pmi_validation_properties(step_file, specs):
    """部品と幾何公差に検証用のプロパティーを足す。足した PROPERTY_DEFINITION の数を、水準ごとに返す。"""
    for product in specs["products"]:
        add_product_properties(step_file, product)
    tolerance_of = tolerances_by_callout(step_file)
    for tolerance in specs["tolerances"]:
        add_datum_references(step_file, tolerance_of[tolerance["callout"]], tolerance["datum_references"])
    return {"products": len(specs["products"]), "datum_references": len(specs["tolerances"])}


def add_product_properties(step_file, product):
    representation = product["representation"]
    items = [
        step_file.add(f"INTEGER_REPRESENTATION_ITEM({encode_string(name)},{integer_value(value)})")
        for name, value in product["counts"].items()
    ]
    add_property(step_file, product_definition_shape(step_file, representation), items, context_of(step_file, representation))


def add_datum_references(step_file, tolerance, text):
    """幾何公差の実体に、'datum references' を付ける。文脈は、立体の形状の表現の文脈と同じにする。"""
    item = step_file.add(f"DESCRIPTIVE_REPRESENTATION_ITEM('datum references',{encode_string(text)})")
    add_property(step_file, tolerance, [item], shape_context(step_file))


def add_property(step_file, definition, items, context):
    """10.3 節の形の PROPERTY_DEFINITION、REPRESENTATION、PROPERTY_DEFINITION_REPRESENTATION を足す。"""
    property_definition = step_file.add(f"PROPERTY_DEFINITION({encode_string(PROPERTY_NAME)},'',{reference(definition)})")
    representation = step_file.add(f"REPRESENTATION('',{references_list(items)},{context})")
    step_file.add(f"PROPERTY_DEFINITION_REPRESENTATION({reference(property_definition)},{reference(representation)})")


def integer_value(value):
    """INTEGER_REPRESENTATION_ITEM の値を、末尾に小数点を付けて書く（10.1 節の注記）。"""
    return f"{int(value)}."


# ここから後は、ファイルの中を探す関数である。


def product_definition_shape(step_file, representation):
    """形状の表現を使う SHAPE_DEFINITION_REPRESENTATION の、PRODUCT_DEFINITION_SHAPE の番号を返す。"""
    for number in step_file.numbers_of("SHAPE_DEFINITION_REPRESENTATION"):
        definition, used = split_parameters(step_file.records[number])
        target = int(definition.lstrip("#"))
        if used == reference(representation) and step_file.records[target].startswith("PRODUCT_DEFINITION_SHAPE"):
            return target
    raise ValueError(f"#{representation} の形状の表現に、PRODUCT_DEFINITION_SHAPE がない。")


def context_of(step_file, representation):
    return split_parameters(step_file.records[representation])[2]


def shape_context(step_file):
    """最初の SHAPE_DEFINITION_REPRESENTATION が使う形状の表現の文脈を返す。"""
    for number in step_file.numbers_of("SHAPE_DEFINITION_REPRESENTATION"):
        used = split_parameters(step_file.records[number])[1]
        return context_of(step_file, int(used.lstrip("#")))
    raise ValueError("ファイルに SHAPE_DEFINITION_REPRESENTATION がない。")


def tolerances_by_callout(step_file):
    """DRAUGHTING_CALLOUT の名前から、それに結び付く意味を持つ PMI の実体の番号を引く辞書を返す。

    結び付きは、PMI の推奨手順 7.3 節の DRAUGHTING_MODEL_ITEM_ASSOCIATION の definition と identified_item である。
    DRAUGHTING_CALLOUT の名前は、FreeCAD の PMI のオブジェクトの Name である（presentation.py）。
    """
    out = {}
    for number in step_file.numbers_of("DRAUGHTING_MODEL_ITEM_ASSOCIATION"):
        parameters = split_parameters(step_file.records[number])
        callout = step_file.records[int(parameters[4].lstrip("#"))]
        if callout.startswith("DRAUGHTING_CALLOUT"):
            out[decode_string(split_parameters(callout)[0])] = int(parameters[2].lstrip("#"))
    return out
