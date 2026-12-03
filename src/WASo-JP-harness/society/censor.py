"""検閲とレビューの回の進め方。

send(m) ⇔ F_S(m) = ∅ ∧ ∀c ∈ {W', N, F}: V̂_{k,c}(m) = ∅（formalization.md の「検閲の回」）。
全ての回で、エディターごとにカナリア p_c を一つ埋め込み、見逃したエディターの結果を捨てる（canary.py）。
反論には、ジャッジのカナリアを並べ、カナリアを認めたジャッジの判定を捨てる。
"""
import json
import random
import re
from pathlib import Path

from society import REPO, canary, media, plugins, rules, store

ROUNDS = 4
RETRIES = 2


# ---- 強いルール ----

def strong_findings(text):
    from society import strong
    return strong.check(text)


NOQA = re.compile(r"^noqa(:\s*[\w,]+)?\s*")


def python_prose(source):
    """Python のファイルの、コメントと docstring の行だけを残した文章。ほかの行は空行にし、行の番号を保つ。

    lint は空行までを一つの段落として読むので、コードの行を空行にすると、コメントと docstring が段落になる。
    """
    import ast
    import io
    import tokenize

    lines = [""] * (source.count("\n") + 1)
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and ast.get_docstring(node):
            first = node.body[0].lineno - 1
            for i, line in enumerate(ast.get_docstring(node).splitlines()):
                lines[first + i] = line
    for tok in tokenize.generate_tokens(io.StringIO(source).readline):
        if tok.type == tokenize.COMMENT:
            lines[tok.start[0] - 1] = NOQA.sub("", tok.string.lstrip("#").strip())
    return "\n".join(lines)


def review_text(path):
    """強いルールの検査に渡す文章。Python のファイルでは、コードの行は文章でないので、コメントと docstring だけにする。"""
    if media.is_binary(path):
        return ""
    text = (REPO / path).read_text(encoding="utf-8")
    return python_prose(text) if str(path).endswith(".py") else text


def format_findings(findings):
    return "\n".join(
        f"- [{f.get('censor', 'S')}] {f.get('rule')}：「{f.get('quote')}」 {f.get('message') or f.get('basis') or ''}".rstrip()
        for f in findings)


# ---- 埋め込み ----

def overlaps(a, b):
    a, b = (a or "").strip(), (b or "").strip()
    return bool(a and b) and (a in b or b in a)


# ---- エディターに渡すコンテクスト κ_c ----

def tree_and_headings(paths):
    dirs = sorted({str(Path(p).parent).replace("\\", "/") for p in paths})
    lines = ["## ディレクトリーツリー"]
    for d in dirs:
        lines.append(f"{d}/")
        for child in sorted((REPO / d).iterdir()):
            lines.append(f"  {child.name}{'/' if child.is_dir() else ''}")
    lines.append("\n## 見出しの一覧")
    for p in paths:
        text = media.readable(p)
        heads = [l for l in text.splitlines() if re.match(r"#{1,6} ", l)]
        lines.append(f"{p}（{len(text):,} 字、見出し {len(heads)} 個）")
        lines += [f"  {h}" for h in heads]
    return "\n".join(lines)


def with_canary(body, planted, here=True):
    return canary.insert(body, planted) if planted and here else body


def translation_parts(rv):
    """和訳のレビューで、対象の前に置く原文と、用語集と対応表。"""
    parts = [f'<原文 path="{a}" 訳文="{b}">\n{(REPO / a).read_text(encoding="utf-8").rstrip()}\n</原文>'
             for a, b in reversed(rv["units"] or [])]
    refs = [f"<{f.stem} path=\"{f.relative_to(REPO).as_posix()}\">\n" + f.read_text(encoding="utf-8") + f"\n</{f.stem}>"
            for f in reference_files(rv["paths"])]
    return refs + parts


def target_text(job):
    """エディターが読む対象。埋め込みはここで入れる。"""
    planted = job["planted"]
    if job["target"] == "msg":
        m = store.one("SELECT * FROM messages WHERE id = ?", job["target_id"])
        return f"<対象 種類=\"メッセージ\">\n{with_canary(m['content'], planted)}\n</対象>"
    rv = store.one("SELECT * FROM reviews WHERE id = ?", job["target_id"])
    index = (planted or {}).get("file_index", 0)
    parts = [f'<対象 path="{p}">\n{with_canary(media.readable(p), planted, i == index).rstrip()}\n</対象>'
             for i, p in enumerate(rv["paths"])]
    if rv["kind"] == "translation":
        parts = translation_parts(rv) + parts
    if job["censor"] == "F":
        parts.append(tree_and_headings(rv["paths"]))
    return "\n\n".join(parts)


def reference_files(paths):
    """訳文に近い用語集（glossary.md）と、規定の種類の対応表（forms.md）。

    訳文のディレクトリーから docs/md-ref まで上にたどり、用語の表を持つ最初の glossary.md を使う。
    用語の表は「| 英語 | 訳語 |」の見出しで見分ける。COGA の §7 の訳文も glossary.md という名前だからである。
    表の大きい用語集は、glossary.md を索引にし、表をリンク先のファイルに分ける（WAISO-JP の glossary/）。
    COGA の訳文は docs/md-ref/glossary.md、WAISO の訳文は docs/md-ref/WAISO-JP/glossary.md とその表になる。
    """
    top = REPO / "docs" / "md-ref"
    d = (REPO / paths[0]).parent if paths else top
    while top in d.parents or d == top:
        tables = glossary_tables(d / "glossary.md")
        if tables:
            return [d / "glossary.md", *[t for t in tables if t != d / "glossary.md"],
                    *[f for f in (d / "forms.md",) if f.is_file()]]
        d = d.parent
    return [top / "glossary.md"]


GLOSSARY_LINK = re.compile(r"\]\(([^)#\s]+\.md)\)")


def glossary_tables(index):
    """index と、index からリンクした .md のうち、用語の表を持つファイル。index がなければ空。"""
    if not index.is_file():
        return []
    text = index.read_text(encoding="utf-8")
    linked = [(index.parent / t).resolve() for t in GLOSSARY_LINK.findall(text)]
    candidates = [index, *[f for f in linked if f.is_file()]]
    return [f for f in candidates if "| 英語 | 訳語 |" in f.read_text(encoding="utf-8")]


def planted_neighbors(job):
    """埋め込みの前後で、構成の指摘が引く行。前後の見出しと、前後の段落の先頭行である。

    N と F のエディターは、埋め込みで崩れた構成を、埋め込みの外の行を引いて指摘する。
    埋め込んだ見出しは、次の本当の見出しまでの階層を変えるので、後ろの見出しも含める。
    """
    planted = job["planted"]
    paragraphs = planted_source(job).split("\n\n")
    at = min(planted["at"], len(paragraphs))
    before, after = paragraphs[:at], paragraphs[at:at + 1]
    heading = first_heading(line for par in reversed(before) for line in reversed(par.splitlines()))
    following = first_heading(line for par in paragraphs[at:] for line in par.splitlines())
    firsts = [par.strip().splitlines()[0] for par in before[-1:] + after if par.strip()]
    return [line for line in [heading, following, *firsts] if line]


def planted_source(job):
    """主のカナリアを埋め込む前の、エディターが読む文章。試行中のカナリアは先に入れる（canary.insert と同じ順）。"""
    if job["target"] == "msg":
        text = store.one("SELECT content FROM messages WHERE id = ?", job["target_id"])["content"]
    else:
        paths = store.one("SELECT paths FROM reviews WHERE id = ?", job["target_id"])["paths"]
        text = (REPO / paths[job["planted"].get("file_index", 0)]).read_text(encoding="utf-8")
    trial = job["planted"].get("trial")
    return canary.insert(text, trial) if trial else text


def first_heading(lines):
    return next((line for line in lines if re.match(r"#{1,6} ", line)), None)


def job_prompt(job):
    if canary.is_generation(job):
        return canary.generation_prompt(job)
    kind = "メッセージ" if job["target"] == "msg" else store.one(
        "SELECT kind FROM reviews WHERE id = ?", job["target_id"])["kind"]
    with_commentary = job["target"] != "msg"
    span = rules.SPAN[job["censor"]]
    head = "\n".join([
        f"あなたはエディターで、担当は「{span}」の範囲のルールである。",
        "",
        "## 要点",
        "",
        "- 担当するルールから外れた箇所を、全て挙げる。直し方は書かない。",
        "- 指摘ごとに、該当箇所の引用（quote）、ルール ID（rule）、ルールの本文か解説から引いた根拠の一文（basis）、重大度（severity：Major か Minor）を書く。",
        "- 禁止の語や lint の検査に当たる強いルールの違反を見付けたら、それも挙げる。",
        "- 引用は、対象の文字列をそのまま写す。",
    ])
    if kind == "translation":
        head += "\n- 対象は和訳である。原文と意味が変わった箇所、訳抜け、原文にない語句は 基-2-(1)-ウ で指摘する。"
    if job["target"] == "msg" and job["censor"] == "W'":
        keep = store.one("SELECT keep FROM messages WHERE id = ?", job["target_id"])["keep"]
        if keep:
            head += ("\n- 次の語は、珍しい語として強いルールで指摘され、ライターが残した語である。"
                     "読み手の技術者に通じる語か固有名詞かを判定し、どちらでもなければ 基-2-(2)-エ か Ⅰ-1 で指摘する：" + "、".join(keep))
    head += "\n- 最後の応答は「結果を出した。」の一文にする。"
    paths = None if job["target"] == "msg" else store.one("SELECT paths FROM reviews WHERE id = ?", job["target_id"])["paths"]
    body = [head, rules.rule_text(job["censor"], with_commentary, paths), target_text(job)]
    body.append("\n".join([
        "## 指示", "",
        f"上の対象を読み、waso_verdict を 1 回呼ぶ。job は {job['id']} である。",
        "違反がなければ findings を空の配列にする。",
        "waso_verdict の後の最後の応答は「結果を出した。」の一文にする。指摘はこの応答に書かない。",
    ]))
    return "\n\n".join(body)


# ---- 回の作成 ----

def new_job(session, target, target_id, rnd, censor, retry=0, text_for_plant=None):
    # 4 回目の回にも埋め込む。4 回目で見逃したエディターの結果も捨て、指摘のない 4 回目の結果だけで送信する
    planted = canary.pick_editor(censor, text_for_plant) if text_for_plant is not None else None
    return store.insert("jobs", session=session, target=target, target_id=target_id,
                        round=rnd, censor=censor, state="ready", planted=planted, retry=retry)


def open_message(session, snd, rcv, act, content, conv=None, reply=None, revises=None, keep=None):
    rnd = 1
    if revises:
        prev = store.one("SELECT * FROM messages WHERE id = ?", revises)
        if prev is None or prev["state"] != "差戻し":
            raise ValueError("revises には、差し戻されたメッセージの ID を渡す。")
        rnd = prev["round"] + 1
        conv = conv or prev["conv"]
        store.update("messages", revises, state="改訂済み")
    mid = store.insert("messages", session=session, conv=conv or f"{snd}-{rcv}", reply=reply,
                       snd=snd, rcv=rcv, act=act, content=content, state="検閲中",
                       round=rnd, prev=revises, findings=[], keep=keep or [])
    jobs = [new_job(session, "msg", mid, rnd, c, text_for_plant=content) for c in rules.CENSORS]
    jobs += canary.generation_jobs(session, "msg", mid, rnd)
    store.event(session, "message", msg=mid, round=rnd, snd=snd, rcv=rcv, act=act)
    return mid, jobs


def next_round(rv):
    """続きの回の前の条件を確かめ、(次の回の番号, 終わったときの状態) を返す。終わらなければ状態は None。"""
    rid, rnd = rv["id"], rv["round"]
    if store.one("SELECT COUNT(*) n FROM rebuttals WHERE review_id = ? AND state != 'done' AND canary_of IS NULL",
                 rid)["n"]:
        raise ValueError("判定を待っている反論がある。判定が出てから次の回に進む。")
    if rv["state"] != "対応中":
        return rnd, None
    if str(rv.get("seen_round")) != str(rnd):
        raise ValueError(f"この回の指摘をまだ読んでいない。waso_status(review={rid}) で指摘を読み、"
                         "1 件ずつ直すか反論してから、次の回に進む。")
    if not open_findings(rid, rnd):
        return rnd, "完了"
    if rnd >= ROUNDS:
        return rnd, "確認待ち"
    return rnd + 1, None


def strong_round(rid, rnd, paths, new):
    """強いルールの指摘。反論が認められた珍しい語は、次の検査でも指摘しない。

    対象のファイルがないか、検査が動かなかった新しいレビューは、始まらなかったものとして消す。
    """
    try:
        texts = strong_texts(paths)
    except Exception:
        if new:
            store.run("DELETE FROM reviews WHERE id = ?", rid)
        raise
    kept = kept_words(rid)
    found = [dict(f, path=p, censor="S") for p, fs in texts for f in fs
             if not (f.get("rebuttable") and f["quote"] in kept)]
    return [dict(f, fid=f"S{rnd}-{i + 1}") for i, f in enumerate(found)]


def kept_words(rid):
    """反論が認められた、強いルールの指摘の語。"""
    rows = store.rows("SELECT finding FROM rebuttals WHERE review_id = ? AND decision = '認める' AND canary_of IS NULL", rid)
    return {r["finding"]["quote"] for r in rows if r["finding"].get("censor") == "S"}


def strong_texts(paths):
    """(パス, 強いルールの指摘) の列。対象のファイルがなければ ValueError を発生させる。"""
    if missing := [p for p in paths if not (REPO / p).is_file()]:
        raise ValueError(f"レビューの対象のファイルがない：{'、'.join(missing)}。続きの回は、始めた回と同じパスを読む。"
                         "ファイルを動かしたときは、今のパスで新しいレビューを始める。")
    return [(p, strong_findings(review_text(p)) + plugins.strong_findings(REPO / p)) for p in paths]


def open_review(session, owner, kind, paths, units=None, continues=None, log=None):
    """ドキュメントのレビューの回を始める。強いルールの指摘があれば、LLM の回を始めずに返す。"""
    if continues:
        rv = store.one("SELECT * FROM reviews WHERE id = ?", continues)
        if rv is None or rv["state"] not in ("対応中", "強いルールで差戻し"):
            raise ValueError("continues には、対応中か強いルールで差し戻されたレビューの ID を渡す。")
        rid, paths = rv["id"], rv["paths"]
        rnd, closed = next_round(rv)
        if closed:
            store.update("reviews", rid, state=closed)
            dump_review(rid)
            return rid, closed, []
    else:
        rid = store.insert("reviews", session=session, owner=owner, kind=kind, paths=paths,
                           units=units or [], round=1, state="強いルール", findings=[], log=log)
        rnd = 1
    strong = strong_round(rid, rnd, paths, new=not continues)
    if strong:
        store.update("reviews", rid, state="強いルールで差戻し", round=max(rnd, 1), findings=strong)
        return rid, "強いルールで差戻し", strong
    first_text = media.readable(paths[0])
    store.update("reviews", rid, state="検閲中", round=rnd, findings=[])
    jobs = [new_job(session, "review", rid, rnd, c, text_for_plant=first_text) for c in rules.CENSORS]
    jobs += canary.generation_jobs(session, "review", rid, rnd)
    store.event(session, "review", review=rid, round=rnd, paths=paths)
    return rid, "検閲中", jobs


def open_findings(rid, rnd):
    rv = store.one("SELECT * FROM reviews WHERE id = ?", rid)
    accepted = {r["finding"]["fid"] for r in store.rows(
        "SELECT * FROM rebuttals WHERE review_id = ? AND round = ? AND decision = '認める' AND canary_of IS NULL",
        rid, rnd)}
    return [f for f in rv["findings"] if f.get("fid") not in accepted]


# ---- エディターの結果 ----

def submit_generated(job, agent_id, items):
    n = canary.accept_generated(job, items)
    store.update("jobs", job["id"], state="done", agent_id=agent_id, findings=items, valid=1)
    store.event(job["session"], "canary_generated", job=job["id"], censor=job["censor"], n=n)


def discard_verdict(job, agent_id):
    """人間がエージェントを停止した後の結果は、エディターを終わらせるために受け取り、指摘を捨てる。"""
    store.update("jobs", job["id"], agent_id=agent_id)
    store.event(job["session"], "verdict_discarded", job=job["id"], agent=agent_id)


def submit_verdict(job_id, agent_id, findings):
    job = store.one("SELECT * FROM jobs WHERE id = ?", job_id)
    state = job and job["state"]
    if state == "cancelled":
        return discard_verdict(job, agent_id)
    if state != "launched":
        raise ValueError(f"job {job_id} は結果を受け付ける状態にない。")
    if canary.is_generation(job):
        return submit_generated(job, agent_id, findings)
    return record_verdict(job, agent_id, findings)


def record_verdict(job, agent_id, findings):
    job_id = job["id"]
    valid, findings = judge_canary(job, findings) if job["planted"] else (1, findings)
    findings = [dict(f, censor=job["censor"]) for f in findings]
    store.update("jobs", job_id, state="done" if valid else "missed", agent_id=agent_id,
                 findings=findings, valid=valid)
    store.event(job["session"], "verdict", job=job_id, censor=job["censor"], n=len(findings), valid=valid)
    if not valid and job["retry"] < RETRIES:
        new_job(job["session"], job["target"], job["target_id"], job["round"], job["censor"],
                retry=job["retry"] + 1, text_for_plant=first_text(job))
    return settle(job["target"], job["target_id"], job["round"])


def judge_canary(job, findings):
    """(job の有効性, ライターの文章への指摘)。

    埋め込んだ文章のどの行を引いても、その違反に気付いたと扱う。F の埋め込みは数行の文章で、違反の箇所を一行に決めにくい。
    埋め込んだ文章か、その前後の行を引いた指摘は、ライターの文章への指摘ではないので除く。
    """
    planted = job["planted"]
    lines = canary.lines_of(planted)
    trial = canary.lines_of(planted["trial"]) if planted.get("trial") else []
    near = planted_neighbors(job) if job["censor"] in ("N", "F") else []
    caught = lines + (near if job["censor"] == "F" else [])
    valid = int(any(overlaps(f.get("quote"), line) for f in findings for line in caught))
    canary.record_trial(planted, valid, [f.get("quote") for f in findings], overlaps)
    return valid, [f for f in findings if not any(overlaps(f.get("quote"), line) for line in lines + trial + near)]


def first_text(job):
    """やり直しの job に埋め込む位置を決める文章：メッセージの本文か、レビューの最初のファイル。"""
    if job["target"] == "msg":
        return store.one("SELECT content FROM messages WHERE id = ?", job["target_id"])["content"]
    return media.readable(store.one("SELECT paths FROM reviews WHERE id = ?", job["target_id"])["paths"][0])


def settle(target, target_id, rnd):
    """回の全ての job が終わったら、結果をまとめる。まだなら None を返す。"""
    jobs = [j for j in store.rows("SELECT * FROM jobs WHERE target = ? AND target_id = ? AND round = ?",
                                  target, target_id, rnd) if not canary.is_generation(j)]
    if any(j["state"] in ("ready", "launched") for j in jobs):
        return None
    findings, missed = collect(jobs, rnd)
    finish = finish_message if target == "msg" else finish_review
    return finish(target_id, rnd, findings, missed)


def collect(jobs, rnd):
    """エディターごとに、最後のやり直しの job の結果を採る。(指摘に fid を付けた列, 見逃したエディターがいるか)。"""
    last = [max((j for j in jobs if j["censor"] == c), key=lambda j: j["retry"]) for c in rules.CENSORS]
    found = [f for j in last for f in j["findings"] or []]
    return [dict(f, fid=f"{rnd}-{i + 1}") for i, f in enumerate(found)], not all(j["valid"] for j in last)


def planted_of(target, target_id):
    out = []
    for j in store.rows("SELECT planted FROM jobs WHERE target = ? AND target_id = ?", target, target_id):
        if j["planted"] and not j["planted"].get("generate"):
            out += [j["planted"], j["planted"].get("trial")]
    return out


def remove_canaries(target, target_id, session):
    """提出の前に、検知されなかったカナリアを含め、全てのカナリアの段落を対象から取り除く。

    カナリアはエディターが読む写しにだけ入るので、ふつうは何も変わらない。
    写しの文がメッセージかファイルに入ったときだけ、取り除いて events に記録する。
    """
    planted = planted_of(target, target_id)
    if target == "msg":
        m = store.one("SELECT content FROM messages WHERE id = ?", target_id)
        text, n = canary.strip(m["content"], planted)
        if n:
            store.update("messages", target_id, content=text)
            store.event(session, "canary_removed", msg=target_id, n=n)
        return
    for p in store.one("SELECT paths FROM reviews WHERE id = ?", target_id)["paths"]:
        path = REPO / p
        if path.is_file() and not media.is_binary(p):
            text, n = canary.strip(path.read_text(encoding="utf-8"), planted)
            if n:
                path.write_text(text, encoding="utf-8")
                store.event(session, "canary_removed", review=target_id, path=p, n=n)


def finish_message(mid, rnd, findings, missed):
    remove_canaries("msg", mid, store.one("SELECT session FROM messages WHERE id = ?", mid)["session"])
    m = store.one("SELECT * FROM messages WHERE id = ?", mid)
    if not findings and not missed:
        state = "送信済み"
        if m["act"] == "report":
            store.insert("reports", session=m["session"], msg_id=mid, text=m["content"])
    elif rnd >= ROUNDS or missed:
        state = "確認待ち"
    else:
        state = "差戻し"
    store.update("messages", mid, state=state, findings=findings)
    store.event(m["session"], "message_state", msg=mid, state=state, round=rnd)
    return state


def finish_review(rid, rnd, findings, missed):
    remove_canaries("review", rid, store.one("SELECT session FROM reviews WHERE id = ?", rid)["session"])
    state = "完了" if not findings and not missed else ("確認待ち" if missed else "対応中")
    store.update("reviews", rid, state=state, findings=findings)
    rv = store.one("SELECT session FROM reviews WHERE id = ?", rid)
    store.event(rv["session"], "review_state", review=rid, state=state, round=rnd)
    dump_review(rid)
    return state


LOG_RANGE = 32


def log_range(i):
    """range(i)：ID の範囲のディレクトリーの名前。直下を 32 個までにし（規則 D-2）、名前を内容の語で始める（規則 D-5）。"""
    low = LOG_RANGE * ((i - 1) // LOG_RANGE) + 1
    return f"reviews-{low}-{low + LOG_RANGE - 1}"


def dump_review(rid):
    """レビューの全ての回の指摘、反論、判定を、log/range(ID)/review-{ID}.json に書く
    （bootstrap-docs-management-math-code.md「ログの出力先」）。"""
    rv = store.one("SELECT * FROM reviews WHERE id = ?", rid)
    if not rv["log"]:
        return
    jobs = store.rows("SELECT round, censor, state, valid, findings FROM jobs WHERE target = 'review' "
                      "AND target_id = ? ORDER BY id", rid)
    jobs = [j for j in jobs if j["censor"] in rules.CENSORS]
    rebuttals = store.rows("SELECT round, finding, reason, decision, judge_reason FROM rebuttals "
                           "WHERE review_id = ? AND canary_of IS NULL ORDER BY id", rid)
    out = REPO / rv["log"] / log_range(rid) / f"review-{rid}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    data = {"review": rid, "owner": rv["owner"], "kind": rv["kind"], "paths": rv["paths"],
            "state": rv["state"], "round": rv["round"], "jobs": jobs, "rebuttals": rebuttals}
    out.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")


# ---- 反論と判定 ----

def open_rebuttal(session, review_id, fid, reason):
    rv = store.one("SELECT * FROM reviews WHERE id = ?", review_id)
    finding = next((f for f in rv["findings"] if f.get("fid") == fid), None)
    if finding is None or rv["state"] not in ("対応中", "強いルールで差戻し"):
        raise ValueError("対応中のレビューの指摘の ID（fid）を渡す。")
    if finding.get("censor") == "S" and not finding.get("rebuttable"):
        raise ValueError("この強いルールの指摘には反論できない。直す。")
    # ジャッジが起動できなかった反論を出し直すと、前の反論は判定が来ないまま残り、open_review を止める
    for old in store.rows("SELECT * FROM rebuttals WHERE review_id = ? AND round = ? AND state != 'done' "
                          "AND canary_of IS NULL",
                          review_id, rv["round"]):
        if old["finding"].get("fid") == fid:
            store.update("rebuttals", old["id"], state="done", decision="置換")
    return store.insert("rebuttals", session=session, review_id=review_id, round=rv["round"],
                        finding=finding, reason=reason, state="ready")


def rebuttal_section(rb, label):
    """1 件の反論の節。本物の反論の対象はレビューのファイルで、カナリアの対象は、カナリアの段落である。"""
    f = rb["finding"]
    rule_line, commentary = rules.rule_table().get(f.get("rule"), ("", ""))
    # 構成の規則 G と、ほかのハーネスの規則（D-*、WAISO の規則など）は、公用文の表の外にある
    rule_line = rule_line or dict(rules.RULES_G).get(f.get("rule"), "") or plugins.rule_lookup(f.get("rule"))
    parts = [
        f"## 反論 {label}（rebuttal は {rb['id']}）",
        f"### 指摘\n\n```json\n{json.dumps(f, ensure_ascii=False, indent=1)}\n```",
        f"### 反論の理由\n\n{rb['reason']}",
        f"### ルール\n\n{f.get('rule')}：{rule_line}",
    ]
    if rb.get("canary_of"):
        parts.append(f'<対象 path="反論 {label} の段落">\n{rb["canary"]["text"]}\n</対象>')
    return "\n\n".join(parts), commentary


def judge_prompt(rb, canaries=()):
    """本物の反論 rb とジャッジのカナリアを、順を混ぜて並べる。ジャッジは全ての反論に判定を出す。"""
    rv = store.one("SELECT * FROM reviews WHERE id = ?", rb["review_id"])
    items = [rb, *canaries]
    random.shuffle(items)
    sections = [rebuttal_section(x, i + 1) for i, x in enumerate(items)]
    parts = [
        (f"あなたはジャッジである。指摘に対するライターの反論を {len(items)} 件読み、反論ごとに認めるかを決める。"
         "反論は互いに独立している。"),
        f"## 対象の種類\n\n{rv['kind']}（translation は和訳、document はドキュメント）",
        ("## 判定の基準\n\n- 指摘が、ルールの本文か解説に照らして正しいかを読む。\n"
         "- translation では、訳文に書くのは原文の内容である。用語の説明を求める指摘への反論は、基-2-(1)-ウ を根拠に認める。\n"
         "- document では、根拠が対象のファイルと、そこで参照された資料に書かれているかで判定する。"),
        *[s for s, _ in sections],
    ]
    for name in sorted({c for _, c in sections if c}):
        path = rules.OFFICIAL / name
        if path.exists():
            parts.append(f"## 解説：{name}\n\n" + path.read_text(encoding="utf-8"))
    for p in rv["paths"]:
        # レビューの途中で、ほかのライターが対象を移すことがある
        body = media.readable(p) if (REPO / p).exists() else "（このファイルは、移されたか消された。）"
        parts.append(f'<対象 path="{p}">\n' + body + "\n</対象>")
    ids = "、".join(str(x["id"]) for x in items)
    parts.append(f"## 指示\n\nwaso_judgment を、反論ごとに 1 回、合わせて {len(items)} 回呼ぶ。rebuttal は {ids} である。"
                 "decision は「認める」か「却下」、reason は理由の一文である。")
    return "\n\n".join(parts)


def settle_judgment(real_id):
    """本物の反論とカナリアの全てに判定が来たら、カナリアの結果で本物の判定を採るかを決める。"""
    outcome = canary.judge_outcome(real_id)
    if outcome is None:
        return None
    valid, _ = outcome
    real = store.one("SELECT * FROM rebuttals WHERE id = ?", real_id)
    if valid:
        store.update("rebuttals", real_id, state="done", valid=1)
    elif (real["retry"] or 0) < RETRIES:
        # カナリアを認めたジャッジの判定は捨て、新しいジャッジに判定させる
        store.update("rebuttals", real_id, state="ready", decision=None, judge_reason=None, valid=0,
                     retry=(real["retry"] or 0) + 1)
    else:
        store.update("rebuttals", real_id, state="done", decision="却下", valid=0,
                     judge_reason="ジャッジが明らかに誤った反論を認めたので、判定を採らなかった。指摘は残る。")
    store.event(real["session"], "judgment_settled", rebuttal=real_id, valid=valid)
    dump_review(real["review_id"])
    return valid


def submit_judgment(rb_id, agent_id, decision, reason):
    rb = store.one("SELECT * FROM rebuttals WHERE id = ?", rb_id)
    if rb is not None and rb["state"] == "cancelled":
        # 人間がエージェントを停止した後の判定は、ジャッジを終わらせるために受け取り、判定を捨てる
        store.update("rebuttals", rb_id, agent_id=agent_id)
        store.event(rb["session"], "judgment_discarded", rebuttal=rb_id, agent=agent_id)
        return None
    if rb is None or rb["state"] != "launched":
        raise ValueError(f"反論 {rb_id} は判定を受け付ける状態にない。")
    if decision not in ("認める", "却下"):
        raise ValueError("decision は「認める」か「却下」にする。")
    store.update("rebuttals", rb_id, decision=decision, judge_reason=reason, agent_id=agent_id,
                 state="done" if rb["canary_of"] else "judged")
    store.event(rb["session"], "judgment", rebuttal=rb_id, decision=decision)
    settle_judgment(rb["canary_of"] or rb_id)
    return decision