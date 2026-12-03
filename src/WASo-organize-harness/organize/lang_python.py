"""Python のファイルの検査（F-2、C-1、C-2、N-1〜N-3）。構文木は ast、コメントは tokenize で読む。"""
import ast
import io
import tokenize

from organize import finding
from organize.naming import names_findings

# F-2
FN_LINES = 60
DIRECTIVES = ("noqa", "type:", "pragma", "pylint:", "fmt:", "isort:")


def nonblank(lines, first, last):
    return sum(1 for l in lines[first - 1:last] if l.strip())


def comment_above(lines, node):
    """関数の直前（デコレーターの上）に続く # の行の数。"""
    top = min([node.lineno] + [d.lineno for d in node.decorator_list])
    n, i = 0, top - 2
    while i >= 0 and lines[i].lstrip().startswith("#"):
        n, i = n + 1, i - 1
    return n


def function_findings(path, lines, tree):
    out = []
    for node in ast.walk(tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        size = nonblank(lines, node.lineno, node.end_lineno)
        if size > FN_LINES:
            out.append(finding("F-2", path, f"関数 {node.name} が {size} 行（上限 {FN_LINES}）", node.lineno, node.name))
        body = node.body
        doc = 0
        if body and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], "value", None), ast.Constant) \
                and isinstance(body[0].value.value, str):
            doc = nonblank(lines, body[0].lineno, body[0].end_lineno)
            body = body[1:]
        code = nonblank(lines, body[0].lineno, node.end_lineno) if body else 0
        comments = comment_above(lines, node) + doc
        if code and comments > code:
            out.append(finding("C-2", path, f"関数 {node.name} のコメント {comments} 行が本体 {code} 行より長い",
                               node.lineno, node.name))
    return out


def trailing_comments(path, text):
    out = []
    try:
        tokens = list(tokenize.generate_tokens(io.StringIO(text).readline))
    except (tokenize.TokenError, IndentationError, SyntaxError):
        return out
    code_on_line = set()
    for tok in tokens:
        if tok.type == tokenize.COMMENT:
            body = tok.string.lstrip("#").strip()
            if tok.start[0] in code_on_line and not body.startswith(DIRECTIVES):
                out.append(finding("C-1", path, "文と同じ行の後ろのコメント", tok.start[0], tok.string))
        elif tok.type not in (tokenize.NL, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT, tokenize.ENCODING):
            code_on_line.add(tok.start[0])
    return out


def defined_names(tree):
    """(名前, 行, 最上位か, 種類) の列。種類は function、class、variable。"""
    top = set(map(id, tree.body))
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            yield node.name, node.lineno, id(node) in top, "function"
            for a in node.args.args + node.args.kwonlyargs:
                yield a.arg, a.lineno, False, "variable"
        elif isinstance(node, ast.ClassDef):
            yield node.name, node.lineno, id(node) in top, "class"
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            for t in targets:
                for n in ast.walk(t):
                    if isinstance(n, ast.Name):
                        yield n.id, n.lineno, id(node) in top, "variable"


def check(path, text):
    try:
        tree = ast.parse(text)
    except SyntaxError as e:
        return [finding("—", path, f"構文を読めないので、コードの検査を飛ばした：{e.msg}", e.lineno)]
    lines = text.splitlines()
    return (function_findings(path, lines, tree) + trailing_comments(path, text)
            + names_findings(path, list(defined_names(tree))))
