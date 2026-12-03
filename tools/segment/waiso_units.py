"""WAISO の規格の原文をユニットに分けるときに、規格の群によらず使う型と関数。

standards.py（電子回路とドキュメントの規格）と mechanical.py（機械の規格）が使う。
文字の正規化、語数の数え方、ユニットと原文の範囲の型、markdown のエスケープを持つ。
"""
import re
from dataclasses import dataclass, field
from pathlib import Path

from common import Block, Unit, split_long

ROOT = Path(__file__).resolve().parents[2]


# ユニットの種類。キーは units.jsonl の kind、値は表示の名前。
KINDS = {
    "toc": "目次",
    "foreword-changes": "まえがきの変更点",
    "scope": "適用範囲",
    "terms": "用語と定義",
    "catalog-abstract": "販売ページの概要",
    "introduction": "序文",
    "cover": "表紙",
    "history": "ドキュメントの履歴",
    "foreword": "まえがき",
    "body": "本文",
}


# ---------------------------------------------------------------- 文字の正規化

SPACES = re.compile(r"[\u00a0\u2000-\u200a\u202f\u205f\u3000\t]")
CONTROL = re.compile(r"[\x00-\x08\x0b-\x1f\x7f\ufffd]")
LIGATURES = {"\ufb00": "ff", "\ufb01": "fi", "\ufb02": "fl", "\ufb03": "ffi", "\ufb04": "ffl"}


def clean(text):
    """PDF と HTML から写した 1 行を正規化する。語数はこの後の文字で数える。

    制御文字、U+FFFD、「!%>」（IPC の 2 本の抜き出しの崩れ）を除き、合字を分け、
    特殊な空白を半角の空白にする。
    """
    text = text.replace("!%>", "")
    text = CONTROL.sub("", text)
    for k, v in LIGATURES.items():
        text = text.replace(k, v)
    text = SPACES.sub(" ", text)
    return re.sub(r" {2,}", "  ", text).strip()


def words(text):
    return len(text.split())


BULLET = re.compile(r"^[-•]\s+")


def source_words(text):
    """原文の 1 行の語数。行頭の箇条の記号（-、•）は語に数えない。"""
    return words(BULLET.sub("", text))


# ---------------------------------------------------------------- ユニット

@dataclass
class Line:
    """原文の 1 行。no はファイルの行番号（1 から）、text は clean() の後の文字。"""
    no: int
    text: str


@dataclass
class Region:
    """原文から取り出す範囲。検査項目「原文を全て含む」は、範囲ごとに語数を比べる。"""
    kind: str
    file: Path
    lines: list

    @property
    def loc(self):
        return (rel(self.file), self.kind)

    @property
    def words(self):
        return sum(source_words(ln.text) for ln in self.lines)


@dataclass
class WUnit(Unit):
    """common.Unit に、規格、箇条、原文の位置を足したもの。type には kind を入れる。"""
    standard: str = ""
    clause: object = None
    source: str = ""
    first: int = 0
    last: int = 0

    @property
    def text(self):
        """目次は 1 項目 1 行の箇条にし、ほかはブロックの間に空行を置く。"""
        sep = "\n" if self.type == "toc" else "\n\n"
        return sep.join(b.md for b in self.blocks if b.md)


def rel(path):
    return Path(path).resolve().relative_to(ROOT).as_posix()


def slug(std_id):
    """規格の ID を英小文字とハイフンにする（ISO/IEC/IEEE 15288 → iso-iec-ieee-15288）。"""
    return re.sub(r"[^a-z0-9]+", "-", std_id.lower()).strip("-")


MD_SPECIAL = re.compile(r"^([-+*#>]|\d+[.)](?=\s|$))")


def md_escape(text):
    """行頭の markdown の記号と「<」を、文字のまま出るようにエスケープする。"""
    text = text.replace("<", "\\<")
    return MD_SPECIAL.sub(r"\\\1", text)


def md_words(md):
    """markdown の記号（見出しの #、箇条の -、エスケープの \\）を除いた語数。"""
    n = 0
    for line in md.split("\n"):
        line = re.sub(r"^(#+|\s*-)(?=\s)", "", line)
        line = line.replace("\\", "")
        n += words(line)
    return n


def make_unit(std, uid, kind, clause, region, lines, blocks):
    return WUnit(uid, [std["id"], KINDS[kind]], kind, blocks, standard=std["id"], clause=clause,
                 source=rel(region.file), first=lines[0].no, last=lines[-1].no)


def split_unit(u):
    """1,500 語を超えるユニットを common.split_long で分け、規格と位置を引き継ぐ。"""
    pieces = split_long(u)
    if len(pieces) == 1:
        return [u]
    out = []
    for p in pieces:
        nos = [no for b in p.blocks for no in b.loc_lines]
        out.append(WUnit(p.id, p.heading_path, p.type, p.blocks, standard=u.standard,
                         clause=u.clause, source=u.source, first=min(nos), last=max(nos)))
    return out


@dataclass
class LBlock(Block):
    """common.Block に、ブロックが原文のどの行から来たかを足したもの。"""
    loc_lines: list = field(default_factory=list)


def block(md, lines, loc, level=0):
    plain = " ".join(ln.text for ln in lines)
    return LBlock(md, plain, loc, level, loc_lines=[ln.no for ln in lines])


def read_lines(path):
    """原文のファイルを行に分け、clean() で正規化する。行番号は 1 から数える。"""
    text = path.read_text(encoding="utf-8")
    return [Line(i, clean(t)) for i, t in enumerate(text.split("\n"), 1)]

