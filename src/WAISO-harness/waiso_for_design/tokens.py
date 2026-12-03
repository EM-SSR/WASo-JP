"""DTCG の Format Module 2025.10 と Color Module 2025.10 の形式のトークンを読む（design/checks.md「tokens-syntax」）。

$value を持つ JSON のオブジェクトをトークン、ほかのオブジェクトをグループとする。名前は、根からの鍵を「.」でつないだ列である。
"""
import json
import re
from dataclasses import dataclass, field

TYPES = ("color", "dimension", "fontFamily", "fontWeight", "duration", "cubicBezier", "number", "strokeStyle", "border",
         "transition", "shadow", "gradient", "typography")
COLOR_SPACES = ("srgb", "srgb-linear", "hsl", "hwb", "lab", "lch", "oklab", "oklch", "display-p3", "a98-rgb",
                "prophoto-rgb", "rec2020", "xyz-d65", "xyz-d50")
ALIAS = re.compile(r"^\{([^{}]+)\}$")
EXTENSION = "org.waiso"


@dataclass
class Token:
    name: str
    value: object
    own_type: str = ""
    group_type: str = ""
    extensions: dict = field(default_factory=dict)


class Tree:
    def __init__(self, doc):
        self.doc = doc
        self.tokens = {}
        self.bad_names = []
        self._walk(doc, [], "")

    def _walk(self, node, path, inherited):
        group_type = node.get("$type", inherited) if isinstance(node, dict) else inherited
        for key, child in node.items():
            if key.startswith("$") or not isinstance(child, dict):
                continue
            if any(c in key for c in "{}.") or key.startswith("$"):
                self.bad_names.append(".".join([*path, key]))
            name = ".".join([*path, key])
            if "$value" in child:
                self.tokens[name] = Token(name, child["$value"], child.get("$type", ""), group_type,
                                          child.get("$extensions") or {})
            else:
                self._walk(child, [*path, key], group_type)

    def target(self, value):
        """参照の先のトークンの名前。{a.b} の形と、$ref の JSON ポインター（#/a/b/$value の前まで）を読む。"""
        if isinstance(value, str) and (m := ALIAS.match(value)):
            return m.group(1)
        if isinstance(value, dict) and isinstance(value.get("$ref"), str):
            parts = [p for p in value["$ref"].lstrip("#/").split("/") if p and p != "$value"]
            return ".".join(parts)
        return None

    def resolve(self, name, seen=()):
        """参照をたどった先のトークン。先がないか、参照が循環すれば None。"""
        if name in seen or name not in self.tokens:
            return None
        token = self.tokens[name]
        nxt = self.target(token.value)
        return token if nxt is None else self.resolve(nxt, (*seen, name))

    def type_of(self, name):
        """型は、トークンの $type、先祖のグループの $type、参照先のトークンの型の順で決める。"""
        token = self.tokens[name]
        if token.own_type or token.group_type:
            return token.own_type or token.group_type
        final = self.resolve(name)
        return self.type_of(final.name) if final is not None and final.name != name else ""

    def color(self, name):
        """型が color のトークンの値（参照をたどった後）。"""
        final = self.resolve(name)
        return None if final is None else final.value

    def waiso(self, name):
        return (self.tokens[name].extensions or {}).get(EXTENSION) or {}

    def top_waiso(self):
        return ((self.doc.get("$extensions") or {}).get(EXTENSION)) or {}


def load(path):
    return Tree(json.loads(path.read_text(encoding="utf-8")))


def reference(text):
    """contrast の against や distinct の from に書いた参照 {a.b} か名前を、トークンの名前にする。"""
    m = ALIAS.match(text)
    return m.group(1) if m else text
