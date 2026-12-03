"""GVP G(M) を、XCAF で立体のラベルが持つ属性にする。

値は FreeCAD が計算した送り手の値である。ここでは計算し直さない。
受け手の値と比べる検査（gvp-mass、gvp-centroid）は、waiso_for_cad がする。
"""

from OCP.gp import gp_Pnt
from OCP.XCAFDoc import XCAFDoc_Area, XCAFDoc_Centroid, XCAFDoc_Volume


def add_gvp(label, gvp):
    """体積（mm^3）、表面積（mm^2）、重心（mm）を、立体のラベルに付ける。"""
    XCAFDoc_Volume.Set_s(label, gvp["volume"])
    XCAFDoc_Area.Set_s(label, gvp["area"])
    XCAFDoc_Centroid.Set_s(label, gp_Pnt(*gvp["centroid"]))
    return 3
