"""ISO 10303-21 のテキストの DATA 節を、実体の記録に分け、また書き戻す。

ISO 10303-21 は、STEP（ISO 10303。Standard for the Exchange of Product model data）のファイルの書き方である。

part21_patch.py が、この記録を書き換える。このモジュールは、テキストを読む処理と書く処理だけを持つ。
ISO 10303-21 の文字列では、引用符は '' と書く。
文字列の中の括弧と # と ; は、文字列の一部である。そのため、区切りは、文字列の外にある文字だけで決める。
"""

import math
import re

DATA_START = re.compile(r"^DATA;\s*$", re.MULTILINE)
DATA_END = re.compile(r"^ENDSEC;\s*$", re.MULTILINE)
RECORD_START = re.compile(r"#(\d+)\s*=\s*")
REFERENCE = re.compile(r"#(\d+)")
TYPE_NAME = re.compile(r"\s*([A-Z_][A-Z0-9_]*)\s*\(")


class Part21Error(ValueError):
    """テキストが、このモジュールが読む ISO 10303-21 の形でない。"""


class Part21File:
    """DATA 節の前と後のテキストと、実体の記録（番号から本体への辞書）を持つ。

    本体は、「#N =」の後から「;」の前までのテキストである。書き戻すとき、変えない記録の本体は、
    元のテキストのまま書く。
    """

    def __init__(self, text):
        start = DATA_START.search(text)
        end = DATA_END.search(text, start.end()) if start else None
        if end is None:
            raise Part21Error("DATA 節がない。")
        self.head = text[: start.end()]
        self.tail = text[end.start():]
        self.records = dict(split_records(text[start.end(): end.start()]))

    def next_number(self):
        return max(self.records, default=0) + 1

    def add(self, body):
        """本体を、今の最大の番号の次の番号で足し、その番号を返す。"""
        number = self.next_number()
        self.records[number] = body
        return number

    def numbers_of(self, type_name):
        """単純な実体のうち、型が type_name の記録の番号を返す。"""
        return [number for number, body in self.records.items() if entity_type(body) == type_name]

    def text(self):
        lines = [f"#{number} = {body};\n" for number, body in self.records.items()]
        return self.head + "\n" + "".join(lines) + self.tail


def split_records(data_text):
    """DATA 節のテキストを、(番号, 本体) の並びにする。"""
    position = 0
    while True:
        match = RECORD_START.search(data_text, position)
        if match is None:
            return
        end = find_outside_strings(data_text, ";", match.end())
        yield int(match.group(1)), data_text[match.end(): end].strip()
        position = end + 1


def find_outside_strings(text, character, start):
    """start から後で、文字列の外にある最初の character の位置を返す。"""
    inside = False
    for index in range(start, len(text)):
        if text[index] == "'":
            inside = not inside
        elif text[index] == character and not inside:
            return index
    raise Part21Error(f"{start} 字目から後に、文字列の外の {character} がない。")


def outside_strings(body):
    """文字列の中身を空にした本体を返す。参照と区切りを探すときに使う。"""
    return re.sub(r"'(?:[^']|'')*'", "''", body)


def entity_type(body):
    """単純な実体の型の名前を返す。複合の実体（括弧で始まる本体）では None を返す。"""
    match = TYPE_NAME.match(body)
    return match.group(1) if match else None


def references(body):
    return {int(number) for number in REFERENCE.findall(outside_strings(body))}


def split_parameters(body):
    """単純な実体の本体「TYPE(a, b, ...)」の、一番外の括弧の中の属性を並べて返す。"""
    open_index = body.index("(")
    return split_top_level(body[open_index + 1: body.rindex(")")])


def split_top_level(text):
    """コンマで区切った並びを、括弧と文字列の中のコンマで区切らずに分ける。"""
    parts, depth, inside, current = [], 0, False, []
    for character in text:
        if character == "'":
            inside = not inside
        elif not inside and character == "(":
            depth += 1
        elif not inside and character == ")":
            depth -= 1
        elif not inside and depth == 0 and character == ",":
            parts.append("".join(current).strip())
            current = []
            continue
        current.append(character)
    parts.append("".join(current).strip())
    return [] if parts == [""] else parts


def partial_types(body):
    """複合の実体の本体「(A(...) B(...))」を、(型の名前, 属性の並び) の並びにする。"""
    inner = body.strip()[1:-1]
    result, position = [], 0
    while True:
        match = TYPE_NAME.match(inner, position)
        if match is None:
            return result
        close = matching_parenthesis(inner, match.end() - 1)
        result.append((match.group(1), split_top_level(inner[match.end(): close])))
        position = close + 1


def matching_parenthesis(text, open_index):
    depth, inside = 0, False
    for index in range(open_index, len(text)):
        character = text[index]
        if character == "'":
            inside = not inside
        elif not inside and character == "(":
            depth += 1
        elif not inside and character == ")":
            depth -= 1
            if depth == 0:
                return index
    raise Part21Error("閉じる括弧がない。")


def decode_string(literal):
    """ISO 10303-21 の文字列の値（引用符を含む）を、Python の文字列にする。

    \\X2\\ と \\X4\\ は UTF-16 と UTF-32 の 16 進数、\\X\\ は ISO 8859-1 の 1 文字である。
    """
    text = literal[1:-1].replace("''", "'")
    text = re.sub(r"\\X2\\((?:[0-9A-F]{4})+)\\X0\\", lambda match: bytes.fromhex(match.group(1)).decode("utf-16-be"), text)
    text = re.sub(r"\\X4\\((?:[0-9A-F]{8})+)\\X0\\", lambda match: bytes.fromhex(match.group(1)).decode("utf-32-be"), text)
    text = re.sub(r"\\X\\([0-9A-F]{2})", lambda match: bytes.fromhex(match.group(1)).decode("latin-1"), text)
    return text.replace("\\\\", "\\")


def encode_string(value):
    """Python の文字列を、ISO 10303-21 の文字列の値（引用符を含む）にする。

    印字できる ASCII（American Standard Code for Information Interchange）の文字の外の文字は、\\X2\\ か \\X4\\ の形にする。
    """
    pieces = []
    for character in value:
        if character == "'":
            pieces.append("''")
        elif character == "\\":
            pieces.append("\\\\")
        elif " " <= character <= "~":
            pieces.append(character)
        elif ord(character) <= 0xFFFF:
            pieces.append(f"\\X2\\{ord(character):04X}\\X0\\")
        else:
            pieces.append(f"\\X4\\{ord(character):08X}\\X0\\")
    return "'" + "".join(pieces) + "'"


def real(value):
    """数を、ISO 10303-21 の実数の形（小数点を持つ形）にする。"""
    number = float(value)
    if not math.isfinite(number):
        raise Part21Error(f"{value} は、STEP の実数に書けない。")
    mantissa, _, exponent = repr(number).upper().partition("E")
    if "." not in mantissa:
        mantissa += "."
    return mantissa + ("E" + exponent if exponent else "")


def reals(values):
    return "(" + ",".join(real(value) for value in values) + ")"


def reference(number):
    return f"#{number}"


def references_list(numbers):
    return "(" + ",".join(reference(number) for number in numbers) + ")"
