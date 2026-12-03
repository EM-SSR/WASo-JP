"""XCAF のドキュメントを作り、立体と、PMI が指す面と辺のラベルを足す。

FreeCAD の形状は、Placement が恒等でも配置（TopLoc_Location）を持つ。
XCAFDoc_ShapeTool::AddShape は、配置を持つ形状を参照のラベルにする。参照のラベルには、
部分形状のラベルを足せない。そのため、配置を曲面と曲線の座標に移してから足す。
BRepBuilderAPI_Transform は形状の構成を保つので、面と辺の番号は変わらない。
"""

from OCP.BRep import BRep_Builder
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
from OCP.BRepTools import BRepTools
from OCP.TCollection import TCollection_ExtendedString
from OCP.TDataStd import TDataStd_Name
from OCP.TDF import TDF_Label, TDF_LabelSequence
from OCP.TDocStd import TDocStd_Document
from OCP.TopAbs import TopAbs_COMPOUND, TopAbs_EDGE, TopAbs_FACE, TopAbs_SOLID
from OCP.TopExp import TopExp
from OCP.TopLoc import TopLoc_Location
from OCP.TopoDS import TopoDS_Shape
from OCP.TopTools import TopTools_IndexedMapOfShape
from OCP.XCAFApp import XCAFApp_Application
from OCP.XCAFDoc import XCAFDoc_DocumentTool

# FreeCAD の "Face3" と "Edge5" の番号は、TopExp::MapShapes の番号と同じである。
# FreeCAD の Part は、部分形状の番号を TopExp::MapShapes で付けるからである。
ELEMENT_KINDS = {"Face": TopAbs_FACE, "Edge": TopAbs_EDGE}


class XcafModel:
    """XCAF のドキュメントと、立体のラベルと部分形状のラベルを持つ。"""

    def __init__(self):
        self.document = TDocStd_Document(TCollection_ExtendedString("MDTV-XCAF"))
        XCAFApp_Application.GetApplication_s().InitDocument(self.document)
        self.shape_tool = XCAFDoc_DocumentTool.ShapeTool_s(self.document.Main())
        self.solid_labels = []
        self.solid_shapes = []
        self._element_maps = {}
        self._sub_labels = {}

    def add_solid(self, name, brep_path):
        """BREP のファイルを読み、名前を付けた立体のラベルを足す。"""
        shape = placement_in_geometry(single_solid(read_brep(brep_path)))
        label = self.shape_tool.AddShape(shape, False)
        TDataStd_Name.Set_s(label, TCollection_ExtendedString(name))
        self.solid_labels.append(label)
        self.solid_shapes.append(shape)
        return label

    def sub_shape(self, reference):
        """参照 {"solid", "element", "index"} が指す面か辺を返す。"""
        key = (reference["solid"], reference["element"])
        if key not in self._element_maps:
            element_map = TopTools_IndexedMapOfShape()
            shape = self.solid_shapes[reference["solid"]]
            TopExp.MapShapes_s(shape, ELEMENT_KINDS[reference["element"]], element_map)
            self._element_maps[key] = element_map
        return self._element_maps[key].FindKey(reference["index"])

    def sub_label(self, reference):
        """参照が指す面か辺のラベルを返す。同じ参照には、同じラベルを返す。"""
        key = (reference["solid"], reference["element"], reference["index"])
        if key not in self._sub_labels:
            parent = self.solid_labels[reference["solid"]]
            element = self.sub_shape(reference)
            label = TDF_Label()
            if not self.shape_tool.FindSubShape(parent, element, label):
                label = self.shape_tool.AddSubShape(parent, element)
            self._sub_labels[key] = label
        return self._sub_labels[key]

    def label_sequence(self, references):
        """参照の並びを、部分形状のラベルの列にする。"""
        sequence = TDF_LabelSequence()
        for reference in references:
            sequence.Append(self.sub_label(reference))
        return sequence


def single_solid(shape):
    """立体が 1 個だけの複合形状は、その立体にする。FreeCAD のブール演算は複合形状を返す。

    面と辺の番号は変わらない。TopExp::MapShapes は、複合形状の唯一の子を同じ順に数えるからである。
    """
    solids = TopTools_IndexedMapOfShape()
    TopExp.MapShapes_s(shape, TopAbs_SOLID, solids)
    if shape.ShapeType() == TopAbs_COMPOUND and solids.Extent() == 1:
        return solids.FindKey(1)
    return shape


def placement_in_geometry(shape):
    """形状の配置（TopLoc_Location）を、曲面と曲線の座標に移す。理由はモジュールの説明にある。"""
    transform = BRepBuilderAPI_Transform(shape.Located(TopLoc_Location()), shape.Location().Transformation(), True)
    return transform.Shape()


def read_brep(path):
    shape = TopoDS_Shape()
    if not BRepTools.Read_s(shape, str(path), BRep_Builder()):
        raise OSError(f"BREP のファイルを読めない：{path}")
    return shape
