"""コンテクスト C_a の組立て。

C_a = Concat(z_a, wrap(f_π(1)), …, wrap(f_π(n)), t_a)。ファイルは段階 λ の昇順に並べ、
同じ段階の中ではメインエージェントが渡した順を保つ（sorted は安定なので順が保たれる）。
"""
import time

from society import MAIN, REPO, store

STAGES = {0: "原則", 1: "方針", 2: "資料", 3: "指示"}
L_MAX = 120_000


class ComposeError(ValueError):
    pass


def ordered(files):
    return sorted(files, key=lambda f: int(f["stage"]))


def wrap(path, stage):
    text = (REPO / path).read_text(encoding="utf-8")
    return f'<file path="{path}" stage="{STAGES[stage]}">\n{text.rstrip()}\n</file>'


def header(name, role, points):
    lines = [f"あなたの名前は「{name}」、役割は「{role}」である。",
             "メインエージェントの名前は「o」である。メッセージは waso_send で送る。"]
    if points:
        lines.append("## 要点\n\n" + "\n".join(f"- {p}" for p in points))
    return "\n\n".join(lines)


def pieces(ctx, strict=True):
    """連結する部分を順に返す。strict が偽なら、読めないファイルは本文を空にして error を付ける。"""
    out = [{"kind": "header", "text": header(ctx["name"], ctx["role"], ctx["points"] or [])}]
    for f in ordered(ctx["files"]):
        piece = {"kind": "file", "path": f["path"], "stage": int(f["stage"])}
        try:
            piece["text"] = wrap(f["path"], int(f["stage"]))
        except (OSError, KeyError, ValueError) as e:
            if strict:
                raise
            piece.update(text="", error=f"{type(e).__name__}: {e}")
        out.append(piece)
    out.append({"kind": "instruction", "stage": 3, "text": "## 指示\n\n" + (ctx["instruction"] or "").strip()})
    return out


def text_of(ctx):
    return "\n\n".join(p["text"] for p in pieces(ctx))


def parts(ctx):
    """各部分の位置と長さ（字）。区切りの 2 字は、前の部分の後に数える。"""
    out, start = [], 0
    for p in pieces(ctx, strict=False):
        n = len(p.pop("text"))
        out.append({**p, "start": start, "length": n})
        start += n + 2
    return {"parts": out, "length": max(start - 2, 0), "limit": L_MAX}


def preview(cid, files, points, instruction):
    """保存しないで、編集中のコンテクストの部分を返す。"""
    ctx = store.one("SELECT * FROM contexts WHERE id = ?", cid)
    if ctx is None:
        raise ComposeError("コンテクストがない。")
    draft = {**ctx, "files": files if files is not None else ctx["files"],
             "points": points if points is not None else ctx["points"],
             "instruction": instruction if instruction is not None else ctx["instruction"]}
    for f in draft["files"]:
        path = (REPO / f["path"]).resolve()
        if REPO.resolve() not in path.parents:
            raise ComposeError(f"リポジトリーの中のファイルを指定する：{f['path']}")
    return parts(draft)


def validate(files):
    for f in files:
        if int(f["stage"]) not in STAGES:
            raise ComposeError(f"段階 {f['stage']} は 0〜3 のどれかにする：{f['path']}")
        path = (REPO / f["path"]).resolve()
        if REPO.resolve() not in path.parents or not path.is_file():
            raise ComposeError(f"リポジトリーの中のファイルを指定する：{f['path']}")


def create(session, role, name, files, points, instruction, author=MAIN):
    validate(files)
    cid = store.insert("contexts", session=session, role=role, name=name,
                       points=points or [], files=ordered(files),
                       instruction=instruction, status="draft")
    store.insert("context_versions", context_id=cid, version=0, points=points or [], files=ordered(files),
                 instruction=instruction, author=author)
    text = text_of(store.one("SELECT * FROM contexts WHERE id = ?", cid))
    if len(text) > L_MAX:
        store.update("contexts", cid, status="rejected")
        raise ComposeError(f"コンテクストが {len(text):,} 字で、上限の {L_MAX:,} 字を超える。ファイルを減らす。")
    store.event(session, "compose", context=cid, files=[f["path"] for f in files])
    return cid, len(text)


def last_version(cid):
    return store.one("SELECT MAX(version) n FROM context_versions WHERE context_id = ?", cid)["n"] or 0


def version_statements(ctx, content, author, reverts, event, **data):
    """contexts の内容の変更、版 v_{n+1} の追加、events の追加の 3 文。store.many で 1 回の commit にする。"""
    n = last_version(ctx["id"]) + 1
    row = [store.arg(content["points"]), store.arg(content["files"]), content["instruction"]]
    return n, [
        ("UPDATE contexts SET points = ?, files = ?, instruction = ? WHERE id = ?", [*row, ctx["id"]]),
        (("INSERT INTO context_versions (context_id, version, points, files, instruction, author, reverts, created) "
          "VALUES (?, ?, ?, ?, ?, ?, ?, ?)"), [ctx["id"], n, *row, author, reverts, time.time()]),
        ("INSERT INTO events (session, t, kind, data) VALUES (?, ?, ?, ?)",
         [ctx["session"], time.time(), event, store.arg(dict(data, context=ctx["id"], version=n))]),
    ]


def edit(cid, files=None, points=None, instruction=None):
    ctx = store.one("SELECT * FROM contexts WHERE id = ?", cid)
    if ctx is None or ctx["status"] != "draft":
        raise ComposeError("起動の前のコンテクストを編集する。")
    if files is not None:
        validate(files)
    content = {"files": ordered(files) if files is not None else ctx["files"],
               "points": points if points is not None else ctx["points"],
               "instruction": instruction if instruction is not None else ctx["instruction"]}
    _, statements = version_statements(ctx, content, "h", None, "context_edit", by="h")
    store.many(statements)


def versions(cid):
    """V(c)：版の列。各版の内容を含む。"""
    return store.rows("SELECT * FROM context_versions WHERE context_id = ? ORDER BY version", cid)


def valid_version(ctx, version):
    """版 v が通らない検査の名前の列。ok(v) ⇔ 列が空（gui-operations.md「取り消せる変更の集合」）。"""
    failed = []
    stages = [int(f["stage"]) for f in version["files"]]
    if stages != sorted(stages):
        failed.append("段階の順")
    try:
        validate(version["files"])
    except ComposeError:
        failed.append("ファイル")
        return failed
    if len(text_of({**ctx, **{k: version[k] for k in ("files", "points", "instruction")}})) > L_MAX:
        failed.append("長さ")
    return failed


REVERT_REFUSED = {"sent": "送信済みのコンテクストは取り消せない。エージェントは既に C_a を受け取った。",
                  "rejected": "組立てを拒否したコンテクストは取り消せない。"}


def revert(cid, version):
    """変更の取消し：版 v_u の内容で版 v_{n+1} を作る。前の版は変えない。n+1 を返す。"""
    ctx = store.one("SELECT * FROM contexts WHERE id = ?", cid)
    if ctx is None:
        raise ComposeError(f"コンテクスト {cid} はない。")
    if ctx["status"] != "draft":
        raise ComposeError(REVERT_REFUSED.get(ctx["status"], f"状態が {ctx['status']} のコンテクストは取り消せない。"))
    n, u = last_version(cid), int(version)
    if not 0 <= u < n:
        raise ComposeError(f"取り消して戻る版は 0〜{n - 1} のどれかにする。")
    target = store.one("SELECT * FROM context_versions WHERE context_id = ? AND version = ?", cid, u)
    if failed := valid_version(ctx, target):
        raise ComposeError(f"版 {u} は、次の検査を通らない：{'、'.join(failed)}")
    new, statements = version_statements(ctx, target, "h", u, "context_revert", back_to=u)
    store.many(statements)
    return new
