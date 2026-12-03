"""W3C COGA（Making Content Usable, 2021-04-29 版）の HTML をユニットに分け、units.jsonl と .md を書く。"""
import argparse
import re
import sys
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path

from common import (BODY, PATTERN, RECORD, STORY, TABLE, TERM, Block, Unit,
                    report, split_long, write_units)

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / ".work/units/coga"

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
        "source", "track", "wbr"}
# p の中でこれらが始まったら、p は閉じたものとする（HTML の省略規則）。
CLOSES_P = {"address", "blockquote", "div", "dl", "figure", "h1", "h2", "h3", "h4", "h5",
            "h6", "hr", "ol", "p", "pre", "section", "table", "ul", "nav"}
BLOCK = CLOSES_P | {"li", "dt", "dd", "tr", "td", "th", "figcaption", "tbody", "thead",
                    "body", "html", "head", "main", "aside", "details", "summary"}
HEADING = {"h1": 1, "h2": 2, "h3": 3, "h4": 4, "h5": 5, "h6": 6}


# ---------------------------------------------------------------- HTML の木

class Node:
    def __init__(self, tag, attrs, parent=None):
        self.tag, self.attrs, self.parent = tag, dict(attrs), parent
        self.children = []

    def cls(self):
        return (self.attrs.get("class") or "").split()


class TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", {})
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        if tag in CLOSES_P and any(n.tag == "p" for n in self.stack):
            self._close("p")
        if tag == "li":
            self._close_open("li", stop={"ul", "ol"})
        if tag in ("dt", "dd"):
            self._close_open("dt", stop={"dl"})
            self._close_open("dd", stop={"dl"})
        node = Node(tag, attrs, self.stack[-1])
        self.stack[-1].children.append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        node = Node(tag, attrs, self.stack[-1])
        self.stack[-1].children.append(node)

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        self._close(tag)

    def handle_data(self, data):
        self.stack[-1].children.append(data)

    def _close(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def _close_open(self, tag, stop):
        for i in range(len(self.stack) - 1, 0, -1):
            t = self.stack[i].tag
            if t in stop:
                return
            if t == tag:
                del self.stack[i:]
                return


def parse(path):
    b = TreeBuilder()
    b.feed(Path(path).read_text(encoding="utf-8"))
    return b.root


def skipped(n):
    """原文に数えない要素。目次、スクリプト、隠し要素（定義の参照一覧）、自己リンクの §、
    「Back to Top」、ロゴの画像。"""
    if not isinstance(n, Node):
        return False
    if n.tag in ("script", "style", "nav", "template", "head", "img"):
        return True
    if "hidden" in n.attrs or n.attrs.get("id") in ("toc", "back-to-top"):
        return True
    if "self-link" in n.cls() or "dfn-panel" in n.cls():
        return True
    return False


def find(node, pred):
    if isinstance(node, Node):
        if pred(node):
            return node
        for c in node.children:
            r = find(c, pred)
            if r is not None:
                return r
    return None


# ---------------------------------------------------------------- 原文の語数

def plain_text(node):
    """要素の文字を、ブロック要素の境目に空白を入れてつなぐ。"""
    out = []

    def walk(n):
        if isinstance(n, str):
            out.append(n)
            return
        if skipped(n):
            return
        if n.tag in BLOCK or n.tag == "br":
            out.append(" ")
        for c in n.children:
            walk(c)
        if n.tag in BLOCK:
            out.append(" ")

    walk(node)
    return " ".join("".join(out).split())


def count_source(body):
    """節（section の id）ごとの語数。section の外の文字は '(head)' に数える。

    md への変換とは別に、木をそのままたどって数える。変換で落ちた文字があれば差に出る。
    """
    buf = defaultdict(list)

    def walk(n, loc):
        if isinstance(n, str):
            buf[loc].append(n)
            return
        if skipped(n):
            return
        if n.tag == "section":
            loc = n.attrs.get("id", loc)
        if n.tag in BLOCK or n.tag == "br":
            buf[loc].append(" ")
        for c in n.children:
            walk(c, loc)
        if n.tag in BLOCK:
            buf[loc].append(" ")

    walk(body, "(head)")
    return Counter({loc: len("".join(parts).split()) for loc, parts in buf.items()})


MD_MARK = re.compile(r"^\s*(#+|>|-|\d+\.|:)(?=\s|$)")
MD_TOKEN = {"|", "<br>", "---|"}


def md_words(md):
    """markdown の記号（行頭の #、>、-、1.、:、表の |、<br>、強調の *）を除いた語数。

    ブロックの plain の語数と比べ、markdown に変える途中で落ちた文字や増えた文字を見つける。
    """
    n = 0
    for line in md.split("\n"):
        if line.startswith("#"):
            # 見出しの「1.」は節番号なので語に数える。
            line = line.lstrip("#")
        else:
            while MD_MARK.match(line):
                line = MD_MARK.sub("", line, count=1)
        line = re.sub(r"\|(-+\|)+", " ", line)
        # 表のセルの中の箇条（<br> のあとの「- 」「1. 」）。
        line = re.sub(r"(<br>|\|)\s+(-|\d+\.)\s", r"\1 ", line)
        line = line.replace("**", "").replace("`", "")
        line = re.sub(r"(?<!\S)\*|\*(?!\S)", "", line)
        n += sum(1 for t in line.split() if t not in MD_TOKEN)
    return n


def check_markdown(units):
    """ブロックごとに md の語数と plain の語数を比べ、差のあるブロックを表示する。"""
    bad = 0
    for u in units:
        for b in u.blocks:
            if md_words(b.md) != b.words:
                bad += 1
                print(f"  md と原文の語数の差: {u.id}（md {md_words(b.md)}、原文 {b.words}）"
                      f" {b.plain[:60]}")
    print(f"markdown の語数: 差のあるブロック {bad} 件")
    return bad == 0


# ---------------------------------------------------------------- markdown

def inline(n):
    """インライン要素を markdown の文字にする。リンクは文字だけを残す。

    ソースの改行は空白と同じに扱う。行を分けるのは <br> だけにする。
    """
    if isinstance(n, str):
        return re.sub(r"\s+", " ", n)
    if skipped(n):
        return ""
    inner = "".join(inline(c) for c in n.children)
    if n.tag in ("strong", "b"):
        return wrap(inner, "**")
    if n.tag in ("em", "i"):
        return wrap(inner, "*")
    if n.tag == "code":
        return f"`{inner}`"
    if n.tag == "q":
        return f"“{inner}”"
    if n.tag == "br":
        return "\n"
    if n.tag in BLOCK:
        return " " + inner + " "
    return inner


def wrap(inner, mark):
    """強調の記号を文字の内側に付ける。前後の空白は記号の外に残す（語がくっつかないように）。"""
    body = inner.strip()
    if not body:
        return inner
    lead = " " if inner[:1].isspace() else ""
    tail = " " if inner[-1:].isspace() else ""
    return f"{lead}{mark}{body}{mark}{tail}"


def clean(text):
    lines = [" ".join(l.split()) for l in text.split("\n")]
    return "\n".join(l for l in lines if l)


def has_block(n):
    return any(isinstance(c, Node) and not skipped(c) and c.tag in BLOCK for c in n.children)


def render(n, indent=""):
    """ブロック要素を markdown の行のリストにする。"""
    if isinstance(n, str):
        t = clean(inline(n))
        return [t] if t else []
    if skipped(n):
        return []
    tag = n.tag
    if tag in HEADING:
        return ["#" * HEADING[tag] + " " + clean(inline(n))]
    if tag in ("ul", "ol"):
        out = []
        k = 0
        for c in n.children:
            if isinstance(c, Node) and c.tag == "li":
                k += 1
                mark = f"{k}. " if tag == "ol" else "- "
                body = render_children(c, indent + " " * len(mark))
                if not body:
                    body = [""]
                first = body[0].lstrip()
                out.append(indent + mark + first)
                out += [l for l in body[1:]]
            elif isinstance(c, Node):
                out += render(c, indent)
            elif clean(inline(c)):
                out.append(indent + clean(inline(c)))
        return out
    if tag == "blockquote":
        body = render_children(n, "")
        return ["> " + l if l else ">" for l in body]
    if tag == "table":
        return render_table(n, indent)
    if tag == "dl":
        out = []
        for c in n.children:
            if isinstance(c, Node) and c.tag == "dt":
                out += ["", indent + "**" + clean(inline(c)) + "**"]
            elif isinstance(c, Node) and c.tag == "dd":
                body = render_children(c, indent + "  ")
                out += [indent + ": " + body[0].lstrip()] + body[1:] if body else []
        return out
    if tag in ("p", "figcaption", "dt", "dd", "li", "td", "th") or not has_block(n):
        t = clean(inline(n))
        return [indent + l for l in t.split("\n")] if t else []
    return render_children(n, indent)


def render_children(n, indent):
    """子のブロックを順に描く。ブロックの間のインラインの文字は1つの段落にまとめる。"""
    out, run = [], []

    def flush():
        t = clean("".join(inline(x) for x in run))
        if t:
            out.extend(indent + l for l in t.split("\n"))
        run.clear()

    for c in n.children:
        if isinstance(c, Node) and not skipped(c) and c.tag in BLOCK:
            flush()
            lines = render(c, indent)
            if lines and out and c.tag not in ("li",):
                out.append("")
            out += lines
        else:
            run.append(c)
    flush()
    return out


def render_table(n, indent):
    rows = []

    def walk(x):
        if isinstance(x, Node) and not skipped(x):
            if x.tag == "tr":
                cells = [c for c in x.children if isinstance(c, Node) and c.tag in ("td", "th")]
                rows.append([cell_text(c) for c in cells])
            else:
                for c in x.children:
                    walk(c)

    walk(n)
    if not rows:
        return []
    width = max(len(r) for r in rows)
    rows = [r + [""] * (width - len(r)) for r in rows]
    out = [indent + "| " + " | ".join(rows[0]) + " |",
           indent + "|" + "---|" * width]
    out += [indent + "| " + " | ".join(r) + " |" for r in rows[1:]]
    return out


def cell_text(c):
    """セルの中の箇条や段落は「<br>」でつなぎ、表の1行に収める。"""
    lines = [l.strip() for l in render_children(c, "") if l.strip()]
    return " <br> ".join(lines).replace("|", "\\|")


# ---------------------------------------------------------------- ユニット

def slug(text):
    text = re.sub(r"\((Pattern|User Story)\)", "", text)
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def heading_of(sec):
    for c in sec.children:
        if isinstance(c, Node) and c.tag in HEADING:
            return c
    return None


def title(node):
    """見出しの文字から節番号（bdi.secno）を除いたもの。"""
    if node is None:
        return ""
    parts = []
    for c in node.children:
        if isinstance(c, Node) and "secno" in c.cls():
            continue
        parts.append(inline(c) if isinstance(c, Node) else c)
    return " ".join("".join(parts).split())


def full_title(node):
    return " ".join(inline(node).split()) if node is not None else ""


def blocks_of(node, loc):
    """node の子を、節（section）の手前まで markdown のブロックにする。

    戻り値は (ブロックのリスト, 子の section のリスト)。見出しのブロックは level を持つ。
    """
    blocks, subs, run = [], [], []

    def flush():
        if run:
            t = clean("".join(inline(x) for x in run))
            if t:
                blocks.append(Block(t, plain_of(run), loc))
            run.clear()

    for c in node.children:
        if isinstance(c, Node) and c.tag == "section":
            flush()
            subs.append(c)
            continue
        if isinstance(c, Node) and c.tag == "div" and not skipped(c)                 and find(c, lambda x: x is not c and x.tag == "section"):
            # 節を包むだけの div（§1 の要約など）は、中身を同じ節の子として扱う。
            flush()
            b2, s2 = blocks_of(c, loc)
            if subs and b2:
                raise SystemExit(f"節 {loc} で、子の節のあとに本文がある")
            blocks += b2
            subs += s2
            continue
        if isinstance(c, Node) and not skipped(c) and c.tag in BLOCK:
            flush()
            if subs:
                raise SystemExit(f"節 {loc} で、子の節のあとに本文がある")
            lines = render(c)
            md = re.sub(r"\n{3,}", "\n\n", "\n".join(lines).strip("\n"))
            if md:
                lvl = HEADING.get(c.tag, 0)
                blocks.append(Block(md, plain_text(c), loc, lvl))
        else:
            run.append(c)
    flush()
    return blocks, subs


def plain_of(nodes):
    wrapper = Node("span", {})
    wrapper.children = list(nodes)
    return plain_text(wrapper)


def section_blocks(sec):
    """節を、子の節も含めて全てブロックにする。"""
    blocks, subs = blocks_of(sec, sec.attrs.get("id"))
    for s in subs:
        blocks += section_blocks(s)
    return blocks


def build(root):
    body = find(root, lambda n: n.tag == "body")
    units = []
    carry = []  # 見出しだけの親の節。次のユニットの先頭に入れる。

    def add(uid, path, kind, blocks):
        nonlocal carry
        if blocks and all(b.level for b in blocks):
            carry += blocks
            return
        units.append(Unit(uid, path, kind, carry + blocks))
        carry = []

    top = [c for c in body.children if isinstance(c, Node) and not skipped(c)]
    head = next(n for n in top if "head" in n.cls())
    sections = [n for n in top if n.tag == "section"]
    rest = [n for n in top if n is not head and n.tag != "section"]
    for n in rest:
        if plain_text(n):
            raise SystemExit(f"section の外に本文がある: <{n.tag}> {plain_text(n)[:60]}")

    by_id = {s.attrs.get("id"): s for s in sections}

    # Status：表紙（題、版、編集者、著作権）、Abstract、Status of This Document。
    status = [Block("\n".join(render_children(head, "")).strip(), plain_text(head), "(head)")]
    for sid in ("abstract", "sotd"):
        status += section_blocks(by_id[sid])
    units.append(Unit("status", ["Status of This Document"], RECORD, status))

    for sec in sections:
        sid = sec.attrs.get("id")
        if sid in ("abstract", "sotd"):
            continue
        h = heading_of(sec)
        name = title(h)
        path = [full_title(h)]
        if sid == "summary":
            add("summary", path, BODY, section_blocks(sec))
        elif sid == "introduction_for_usable":
            add("introduction", path, BODY, section_blocks(sec))
        elif sid == "user_needs":
            own, subs = blocks_of(sec, sid)
            add("user-stories", path, STORY, own)
            for k, obj in enumerate(subs, 1):
                own2, stories = blocks_of(obj, obj.attrs["id"])
                opath = path + [full_title(heading_of(obj))]
                add(f"user-stories/objective-{k}", opath, STORY, own2)
                for st in stories:
                    sh = heading_of(st)
                    if "(User Story)" not in full_title(sh):
                        raise SystemExit(f"User Story でない節: {full_title(sh)}")
                    add(f"user-stories/objective-{k}/{slug(title(sh))}",
                        opath + [full_title(sh)], STORY, section_blocks(st))
        elif sid == "design_for_everyone":
            own, subs = blocks_of(sec, sid)
            add("design-guide", path, PATTERN, own)
            k = 0
            for obj in subs:
                oh = heading_of(obj)
                if not title(oh).startswith("Objective"):
                    add(f"design-guide/{slug(title(oh))}", path + [full_title(oh)],
                        PATTERN, section_blocks(obj))
                    continue
                k += 1
                own2, pats = blocks_of(obj, obj.attrs["id"])
                opath = path + [full_title(oh)]
                add(f"design-guide/objective-{k}", opath, PATTERN, own2)
                for pt in pats:
                    ph = heading_of(pt)
                    if "(Pattern)" not in full_title(ph):
                        raise SystemExit(f"Pattern でない節: {full_title(ph)}")
                    add(f"design-guide/objective-{k}/{slug(title(ph))}",
                        opath + [full_title(ph)], PATTERN, section_blocks(pt))
        elif name.startswith("Usability Testing"):
            own, subs = blocks_of(sec, sid)
            add("usability-testing", path, BODY, own)
            for s in subs:
                sh = heading_of(s)
                add(f"usability-testing/{slug(title(sh))}", path + [full_title(sh)],
                    BODY, section_blocks(s))
        elif name.startswith("Use Cases"):
            own, subs = blocks_of(sec, sid)
            add("personas", path, STORY, own)
            for s in subs:
                sh = heading_of(s)
                person = title(sh).split(":")[0]
                add(f"personas/{slug(person)}", path + [full_title(sh)], STORY,
                    section_blocks(s))
        elif sid == "glossary":
            add("glossary", path, TERM, section_blocks(sec))
        elif "appendix" in sec.cls() or name == "References":
            label = re.sub(r"^Appendix:\s*", "", name)
            kind = {"Mapping": TABLE, "Considerations": BODY}.get(label.split()[0], RECORD)
            add(f"appendix/{slug(label)}", path, kind, section_blocks(sec))
        else:
            raise SystemExit(f"どのユニットにも当たらない節: {sid} {name}")
    if carry:
        raise SystemExit("見出しだけの節が最後に残った")

    out = []
    for u in units:
        out += split_long(u)
    return out, body


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("html", help="coga-usable-20210429 の HTML のパス")
    ap.add_argument("--out", default=str(OUT))
    args = ap.parse_args()
    root = parse(args.html)
    units, body = build(root)
    src = count_source(body)
    write_units(units, args.out)
    ok = report(units, src, "節")
    ok = check_markdown(units) and ok
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
