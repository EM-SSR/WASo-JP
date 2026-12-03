"""ccx で解く小さい解析の inp を作る。

1 個目は、20 節点の六面体（C3D20R）を 2 × 1 × 1 個並べた片持ちのはりである。
2 個目は、8 節点のシェル（S8R）を 2 × 2 個並べた片持ちの板である。ccx は、シェルを frd の中で
立体の要素に展開する。2 個の解析は、どちらも、x = 0 の節点を固定し、x の最大の節点に Z の向きの力を加える。
長さの単位は mm、力の単位は N、ヤング率の単位は MPa である。
"""

from itertools import product

from mesh_cases import data_lines

ELEMENT_SIZE = 10.0
SHELL_THICKNESS = 1.0
END_FORCE = -10.0

# ccx の C3D20R の節点の順。角の 8 個、下の面の辺、上の面の辺、縦の辺の中点の順である。
# 各値は、要素の中の格子（0、1、2）の上の位置である。
HEXA20_LATTICE = (
    (0, 0, 0), (2, 0, 0), (2, 2, 0), (0, 2, 0), (0, 0, 2), (2, 0, 2), (2, 2, 2), (0, 2, 2),
    (1, 0, 0), (2, 1, 0), (1, 2, 0), (0, 1, 0), (1, 0, 2), (2, 1, 2), (1, 2, 2), (0, 1, 2),
    (0, 0, 1), (2, 0, 1), (2, 2, 1), (0, 2, 1),
)
QUAD8_LATTICE = ((0, 0), (2, 0), (2, 2), (0, 2), (1, 0), (2, 1), (1, 2), (0, 1))

MATERIAL = """*MATERIAL, NAME=Steel
*ELASTIC
210000, 0.3
"""


def solid_inp(counts=(2, 1, 1)):
    nodes, elements = lattice_mesh(counts, HEXA20_LATTICE)
    lines = node_lines(nodes) + element_lines("C3D20R", elements)
    lines += [MATERIAL, "*SOLID SECTION, ELSET=Eall, MATERIAL=Steel"]
    return "\n".join(lines + step_lines(nodes, 3)) + "\n"


def shell_inp(counts=(2, 2)):
    nodes, elements = lattice_mesh(counts, QUAD8_LATTICE)
    lines = node_lines(nodes) + element_lines("S8R", elements)
    lines += [MATERIAL, "*SHELL SECTION, ELSET=Eall, MATERIAL=Steel", str(SHELL_THICKNESS)]
    return "\n".join(lines + step_lines(nodes, 6)) + "\n"


def lattice_mesh(counts, element_lattice):
    """要素の格子の位置を全体の格子に写し、節点の番号と座標、要素の節点の番号を返す。"""
    numbers = {}
    elements = []
    for origin in product(*(range(count) for count in counts)):
        element = []
        for local in element_lattice:
            point = tuple(2 * base + offset for base, offset in zip(origin, local))
            element.append(numbers.setdefault(point, len(numbers) + 1))
        elements.append(element)
    nodes = {number: tuple(ELEMENT_SIZE * value / 2 for value in point) + (0.0,) * (3 - len(point))
             for point, number in numbers.items()}
    return nodes, elements


def node_lines(nodes):
    return ["*NODE, NSET=Nall"] + [f"{number}, {x}, {y}, {z}" for number, (x, y, z) in sorted(nodes.items())]


def element_lines(ccx_type, elements):
    lines = [f"*ELEMENT, TYPE={ccx_type}, ELSET=Eall"]
    for number, element in enumerate(elements, start=1):
        lines += data_lines([str(number)] + [str(node) for node in element])
    return lines


def step_lines(nodes, fixed_degrees_of_freedom):
    """x = 0 の節点を固定し、x の最大の節点に力を加える静解析の段。"""
    end = max(x for x, _, _ in nodes.values())
    fixed = [number for number, (x, _, _) in nodes.items() if x == 0.0]
    loaded = [number for number, (x, _, _) in nodes.items() if x == end]
    lines = ["*NSET, NSET=Fixed"] + data_lines([str(number) for number in fixed])
    lines.append(f"*BOUNDARY\nFixed, 1, {fixed_degrees_of_freedom}")
    lines += ["*STEP", "*STATIC", "*CLOAD"]
    lines += [f"{number}, 3, {END_FORCE / len(loaded)}" for number in loaded]
    return lines + ["*NODE FILE", "U", "*EL FILE", "S", "*END STEP"]
