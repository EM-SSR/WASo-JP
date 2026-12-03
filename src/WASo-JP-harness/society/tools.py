"""MCP のツール。

呼び手は、PreToolUse のフックが入力に足す _agent（エージェントの ID、メインは "o"）と
_session で決まる。ツールの結果の文は、呼び手が次に行う操作を書く。
"""
import os
import threading
import time

from society import MAIN, ORCHESTRATOR, censor, compose, flow, instance, plugins, store

S = {"type": "string"}
CALLER = {"_agent": S, "_session": S}
# MCP の中継は、1 回の POST を 300 秒で打ち切る（launch.post）。待機は、その前に返す。
WAIT_MAX = 270


def schema(props, required=()):
    return {"type": "object", "properties": {**props, **CALLER}, "required": list(required)}


FILE = {"type": "object", "properties": {"path": S, "stage": {"type": "integer"}}, "required": ["path", "stage"]}
# text と reason は、カナリアを作る job が使う（canary.py）
FINDING = {"type": "object", "properties": {"quote": S, "rule": S, "basis": S, "severity": S, "text": S, "reason": S},
           "required": ["quote", "rule"]}

TOOLS = {
    "waso_start": ("ソサエティーの作業を始める。メインエージェントが最初に 1 回呼ぶ。",
                   schema({"goal": S}, ["goal"])),
    "waso_task": ("タスクを足す。", schema({"title": S}, ["title"])),
    "waso_done": ("タスクの状態を「完了」か「取下げ」にする。",
                  schema({"task": {"type": "integer"}, "state": S}, ["task", "state"])),
    "waso_compose": (("ライターに渡すコンテクストを組み立てる。files の stage は 0 原則、1 方針、2 資料。"
                      "task にタスクの ID を渡すと、そのタスクをライターの担当にして「作業中」にする。"),
                     schema({"role": S, "files": {"type": "array", "items": FILE},
                             "points": {"type": "array", "items": S}, "instruction": S,
                             "task": {"type": "integer"}},
                            ["role", "files", "instruction"])),
    "waso_send": (("ほかのエージェントにメッセージを送る。送る前に検閲を受ける。"
                   "珍しい語の指摘を受けても残す語は keep に並べる。弱いルールのエディターが判定する。"),
                  schema({"to": S, "content": S, "reply": {"type": "integer"}, "revises": {"type": "integer"}, "keep": {"type": "array", "items": S}},
                         ["to", "content"])),
    "waso_post": ("管理システムに作業の記録を書く。書く前に検閲を受ける。",
                  schema({"content": S, "revises": {"type": "integer"}, "keep": {"type": "array", "items": S}}, ["content"])),
    "waso_report": ("ユーザーへの報告を検閲に回す。承認された文をチャットに書く。メインエージェントが使う。",
                    schema({"content": S, "revises": {"type": "integer"}, "keep": {"type": "array", "items": S}}, ["content"])),
    "waso_status": (("メッセージかレビューの状態と、次に起動するエージェントを返す。"
                     "確認待ちのメッセージに decision を渡すと、waso_decide と同じに決める。"),
                    schema({"message": {"type": "integer"}, "review": {"type": "integer"}, "decision": S, "note": S})),
    "waso_inbox": ("自分宛ての新しいメッセージを読む。", schema({})),
    "waso_review": (("書いたファイルのレビューの回を始める。kind は document か translation。"
                     "translation では pairs に [原文のパス, 訳文のパス] を並べる。次の回は continues にレビューの ID を渡す。"
                     "log に記録を書くディレクトリーを渡すと、ID の範囲のディレクトリー（1-32 など）の review-{ID}.json に、"
                     "回ごとの指摘と判定を書く。"),
                    schema({"paths": {"type": "array", "items": S}, "kind": S,
                            "pairs": {"type": "array", "items": {"type": "array", "items": S}},
                            "continues": {"type": "integer"}, "log": S})),
    "waso_rebut": ("レビューの指摘 1 件に反論する。", schema({"review": {"type": "integer"}, "fid": S, "reason": S},
                                                      ["review", "fid", "reason"])),
    "waso_verdict": ("エディターが結果を出す。", schema({"job": {"type": "integer"},
                                               "findings": {"type": "array", "items": FINDING}}, ["job", "findings"])),
    "waso_judgment": ("ジャッジが判定を出す。", schema({"rebuttal": {"type": "integer"}, "decision": S, "reason": S},
                                                      ["rebuttal", "decision", "reason"])),
    "waso_state": ("ソサエティー全体の状態をテキストで返す。", schema({})),
    "waso_decide": ("確認待ちになったサブエージェントのメッセージを、承認（approve）か差戻し（reject）に決める。メインエージェントが使う。",
                    schema({"message": {"type": "integer"}, "decision": S, "note": S}, ["message", "decision"])),
    "waso_wait": (("応答を終えずに待つ。サブエージェントの状態が変わるか、メッセージ、人間の指示、確認待ちが届くと返る。"
                   f"seconds は待つ秒数の最大値で、{WAIT_MAX} 秒を超えない。メインエージェントが使う。"),
                  schema({"seconds": {"type": "integer"}})),
    "waso_rewrite": (("チャットで書き直した、人間に向けた文を渡す。フックが校閲し、違反がなければ、前の違反を書き直されたものとする。"
                      "メインエージェントが使う。"), schema({"text": S}, ["text"])),
    "waso_restart": (("管理システムのサーバーを終了する。次のフックが、新しいコードとデータの表でサーバーを起動する。"
                      "管理システムのコードかデータの表を変更した後に、メインエージェントが使う。reason に理由を書く。"),
                     schema({"reason": S}, ["reason"])),
}


class ToolError(Exception):
    pass


def name_of(session, agent):
    if agent == "o":
        return MAIN
    row = store.one("SELECT name FROM agents WHERE id = ?", agent)
    return row["name"] if row else agent


def launch_lines(jobs, kind="waso-censor", token="job"):
    return "\n".join(f'- Agent(subagent_type="{kind}", prompt="{token}:{j}")' for j in jobs)


def pending_jobs(target, target_id):
    return [j["id"] for j in store.rows(
        "SELECT id FROM jobs WHERE target = ? AND target_id = ? AND state = 'ready' ORDER BY id", target, target_id)]


def message_status(mid):
    m = store.one("SELECT * FROM messages WHERE id = ?", mid)
    if m is None:
        raise ToolError(f"メッセージ {mid} はない。")
    lines = [f"メッセージ {mid}：{m['state']}（{m['round']} 回目）"]
    ready = pending_jobs("msg", mid)
    if ready:
        lines.append("次のエディターを起動する。並行して起動してよい。\n" + launch_lines(ready))
    elif m["state"] == "検閲中":
        lines.append("エディターの結果を待っている。")
    if m["state"] == "差戻し":
        lines.append("指摘：\n" + censor.format_findings(m["findings"]))
        lines.append(f"直した文を、revises={mid} を付けて同じツールで出す。")
    if m["state"] == "確認待ち":
        lines.append("4 回の検閲で指摘が残ったので、確認の一覧に移した。結果は waso_status で確かめる。")
    if m["state"] == "送信済み" and m["act"] == "report":
        lines.append("承認された。次の文を、そのままチャットの応答に書く。\n\n" + m["content"])
    return "\n".join(lines)


def review_status(rid):
    rv = store.one("SELECT * FROM reviews WHERE id = ?", rid)
    if rv is None:
        raise ToolError(f"レビュー {rid} はない。")
    lines = [f"レビュー {rid}：{rv['state']}（{rv['round']} 回目）"]
    ready = pending_jobs("review", rid)
    if ready:
        lines.append("次のエディターを起動する。並行して起動してよい。\n" + launch_lines(ready))
    rbs = [r["id"] for r in store.rows("SELECT id FROM rebuttals WHERE review_id = ? AND state = 'ready' "
                                        "AND canary_of IS NULL", rid)]
    if rbs:
        lines.append("次のジャッジを起動する。\n" + launch_lines(rbs, "waso-judge", "rebut"))
    if rv["state"] in ("対応中", "強いルールで差戻し"):
        # 次の回へ進む前に、この回の指摘を読んだことを記録する（censor.open_review が確かめる）
        store.update("reviews", rid, seen_round=rv["round"])
        lines.append("指摘（fid ごと）：\n" + "\n".join(
            f"- {f.get('fid', '-')} " + censor.format_findings([f])[2:] for f in rv["findings"]))
        lines.append(f"指摘を 1 件ずつ直すか、waso_rebut で反論する。終えたら waso_review(continues={rid}) を呼ぶ。")
    for r in store.rows("SELECT * FROM rebuttals WHERE review_id = ? AND state = 'done' AND decision != '置換' "
                        "AND round = ? AND canary_of IS NULL", rid, rv["round"]):
        lines.append(f"判定 {r['finding'].get('fid')}：{r['decision']}。{r['judge_reason']}")
    return "\n".join(lines)


# 停止したエージェントが呼べない、管理システムに書き込むツール Ω_w（gui-operations.md「停止の後の動作」）
OMEGA_W = {"waso_send", "waso_post", "waso_report", "waso_compose", "waso_review", "waso_rebut", "waso_task",
           "waso_done", "waso_decide"}
# 停止したエージェントが呼べるツール Ω_r（guard.md）
OMEGA_R = ("waso_inbox", "waso_status", "waso_state", "waso_verdict", "waso_judgment")


def delivered_text(m):
    """配達する文。ask と stop の文には、エージェントの手順を添える（design-operations.md）。"""
    head = f"[{m['id']}] {m['snd']} から："
    if m["act"] == "stop":
        return (head + m["content"] + "\n人間があなたを停止した。呼べるツールは " + "、".join(OMEGA_R)
                + " だけである。作業を終える。")
    if m["act"] == "ask":
        return (head + "根拠の説明の要求：" + m["content"] + "\n根拠（読んだファイル、適用したルール、従った指示）を書き、"
                f'waso_send(to="h", reply={m["id"]}) で返す。')
    return head + m["content"]


def deliver(session, agent):
    """呼び手宛ての未配達のメッセージ（send、ask、stop）を返し、配達済みにする。"""
    me = name_of(session, agent)
    msgs = store.rows("SELECT * FROM messages WHERE session = ? AND rcv = ? AND state = '送信済み' "
                      "AND act IN ('send', 'ask', 'stop') AND delivered = 0 ORDER BY id", session, me)
    for m in msgs:
        store.update("messages", m["id"], delivered=1)
    return [delivered_text(m) for m in msgs]


def call(name, args):
    agent = args.pop("_agent", None)
    session = args.pop("_session", None)
    if not agent or not session:
        raise ToolError("フックを通らない呼出しは受け付けない。")
    fn = HANDLERS.get(name)
    if fn is None:
        raise ToolError(f"ツール {name} はない。")
    me = store.one("SELECT state FROM agents WHERE id = ?", agent)
    if me and me["state"] == "停止" and name in OMEGA_W:
        raise ToolError(f"人間があなたを停止したので、{name} は呼べない。作業を終える。")
    with store.cause(name, name_of(session, agent)):
        store.event(session, "tool", tool=name, agent=agent)
        return fn(session, agent, **args)


def t_start(session, agent, goal):
    if agent != "o":
        raise ToolError("waso_start はメインエージェントが呼ぶ。")
    if store.one("SELECT id FROM sessions WHERE id = ?", session) is None:
        store.insert("sessions", id=session, goal=goal, started=time.time())
        store.insert("agents", id=f"o:{session}", session=session, parent=None, role=ORCHESTRATOR, name=MAIN,
                     state="作業中", started=time.time())
    folder = instance.state_dir()
    folder.mkdir(parents=True, exist_ok=True)
    with open(folder / "sessions.txt", "a", encoding="utf-8") as f:
        f.write(session + "\n")
    return f"作業を始めた。目標：{goal}\n管理 GUI：{instance.base()}/"


def t_task(session, agent, title):
    tid = store.insert("tasks", session=session, title=title, state="未着手", owner=name_of(session, agent))
    return f"タスク {tid} を足した。"


def start(session, task):
    """作業中に移る条件（ハーネスの start_refusals）を満たさなければ、ToolError で拒む。"""
    try:
        plugins.check_start(session, task)
    except ValueError as e:
        raise ToolError(str(e))


def t_done(session, agent, task, state):
    if state not in ("完了", "取下げ", "作業中"):
        raise ToolError("state は「作業中」「完了」「取下げ」のどれかにする。")
    if state == "作業中":
        start(session, task)
    store.update("tasks", task, state=state)
    return f"タスク {task} を「{state}」にした。"


def t_compose(session, agent, role, files, instruction, points=None, task=None):
    n = store.one("SELECT COUNT(*) n FROM contexts WHERE session = ? AND role = ?", session, role)["n"] + 1
    name = f"{role}-{n}"
    try:
        cid, length = compose.create(session, role, name, files, points, instruction, author=name_of(session, agent))
    except compose.ComposeError as e:
        raise ToolError(str(e))
    if task:
        start(session, task)
        store.update("tasks", task, state="作業中", owner=name)
    return (f"コンテクスト {cid}（{length:,} 字）を作った。名前は「{name}」である。人間は起動の前に管理 GUI で編集できる。\n"
            f'起動：Agent(subagent_type="waso-writer", description="{name}", prompt="ctx:{cid}")')


def t_message(act):
    def handler(session, agent, content, to=None, reply=None, revises=None, keep=None):
        snd = name_of(session, agent)
        if act == "report" and agent != "o":
            raise ToolError("waso_report はメインエージェントが使う。")
        rcv = {"send": MAIN if to == "o" else to, "post": "Σ", "report": "h"}[act]
        try:
            mid, _ = censor.open_message(session, snd, rcv, act, content, reply=reply, revises=revises, keep=keep)
        except ValueError as e:
            raise ToolError(str(e))
        return message_status(mid)
    return handler


def t_status(session, agent, message=None, review=None, decision=None, note=""):
    # セッションの始めに読んだツールの一覧に waso_decide がないときのために、ここでも決められる
    if message and decision:
        return t_decide(session, agent, message, decision, note)
    if message:
        return message_status(message)
    if review:
        return review_status(review)
    raise ToolError("message か review の ID を渡す。")


def t_inbox(session, agent):
    return "\n".join(deliver(session, agent)) or "新しいメッセージはない。"


def t_review(session, agent, paths=None, kind="document", pairs=None, continues=None, log=None):
    if not continues and not paths:
        raise ToolError("paths か continues を渡す。")
    if kind not in ("document", "translation"):
        raise ToolError("kind は document か translation にする。")
    try:
        rid, _, _ = censor.open_review(session, name_of(session, agent), kind, paths or [], pairs, continues, log)
    except ValueError as e:
        raise ToolError(str(e))
    return review_status(rid)


def t_rebut(session, agent, review, fid, reason):
    try:
        censor.open_rebuttal(session, review, fid, reason)
    except ValueError as e:
        raise ToolError(str(e))
    return review_status(review)


def t_verdict(session, agent, job, findings):
    try:
        state = censor.submit_verdict(job, agent, findings)
    except ValueError as e:
        raise ToolError(str(e))
    return "結果を受け取った。作業を終える。" + (f"（回の結果：{state}）" if state else "")


def t_judgment(session, agent, rebuttal, decision, reason):
    try:
        censor.submit_judgment(rebuttal, agent, decision, reason)
    except ValueError as e:
        raise ToolError(str(e))
    return "判定を受け取った。プロンプトに並んだ全ての rebuttal に判定を出してから、作業を終える。"


def t_decide(session, agent, message, decision, note=""):
    if agent != "o":
        raise ToolError("waso_decide はメインエージェントが使う。")
    m = store.one("SELECT * FROM messages WHERE id = ? AND session = ?", message, session)
    if m is None or m["state"] != "確認待ち" or m["snd"] == MAIN:
        raise ToolError("サブエージェントの、確認待ちのメッセージを決める。メインエージェントのメッセージは人間が管理 GUI で決める。")
    if decision == "approve":
        store.update("messages", message, state="送信済み", delivered=0)
    elif decision == "reject":
        # 差し戻した後も 1 回は検閲を受けられるように、回を 3 に戻す
        store.update("messages", message, state="差戻し", round=min(m["round"], 3))
    else:
        raise ToolError("decision は approve か reject にする。")
    store.event(session, "o_decide", msg=message, decision=decision, note=note)
    return f"メッセージ {message} を「{'送信済み' if decision == 'approve' else '差戻し'}」にした。"


def t_state(session, agent):
    return flow.text(session)


def running_agents(session):
    rows = store.rows("SELECT name FROM agents WHERE session = ? AND role != ? AND state = '作業中' ORDER BY name",
                      session, ORCHESTRATOR)
    return [r["name"] for r in rows]


def has_news(session, agent):
    """呼び手宛ての未配達のメッセージ、人間の指示、確認待ちのメッセージがあるか。"""
    me = name_of(session, agent)
    return any(store.one(sql, *args) for sql, args in (
        ("SELECT id FROM messages WHERE session = ? AND rcv = ? AND state = '送信済み' AND act = 'send' AND delivered = 0",
         (session, me)),
        ("SELECT id FROM instructions WHERE session = ? AND state = 'queued'", (session,)),
        ("SELECT id FROM messages WHERE session = ? AND state = '確認待ち' AND snd != ? AND delivered = 0",
         (session, MAIN))))


def t_wait(session, agent, seconds=WAIT_MAX):
    """サブエージェントの状態が変わるか、知らせが届くまで待つ。知らせの内容は、フックがツールの結果に添える。"""
    if agent != "o":
        raise ToolError("waso_wait はメインエージェントが使う。")
    end = time.time() + min(max(int(seconds), 1), WAIT_MAX)
    before = running_agents(session)
    while time.time() < end and running_agents(session) == before and not has_news(session, agent):
        time.sleep(2)
    return wait_report(before, running_agents(session), has_news(session, agent))


def wait_report(before, now, news):
    done = [a for a in before if a not in now]
    lines = [f"終わったサブエージェント：{'、'.join(done)}" if done else "",
             f"作業中のサブエージェント：{'、'.join(now)}" if now else "作業中のサブエージェントはない。",
             "知らせが届いた。" if news else ""]
    return "\n".join(line for line in lines if line)


def t_rewrite(session, agent, text):
    # 校閲は、PreToolUse のフックが行う（hooks.rewrite）。ここに来たときは、違反がなかった。
    return "書き直しを受け付けた。前の違反は、書き直されたものとした。"


# 応答を返してからサーバーを終了するまでの秒数。応答の送信を、終了で打ち切らない
RESTART_DELAY = 1.0


def t_restart(session, agent, reason):
    """遷移の記録に理由を書き、応答の後にプロセスを終了する。起動は、フックの launch.ensure_server が行う。"""
    if agent != "o":
        raise ToolError("waso_restart はメインエージェントが使う。")
    if not reason.strip():
        raise ToolError("reason に、再起動の理由を書く。")
    # 起動したエディターの判定の送信を、再起動で打ち切らない（打ち切られた job は launched のまま残る）
    running = [r["id"] for r in store.rows("SELECT id FROM jobs WHERE session = ? AND state = 'launched'", session)]
    if running:
        raise ToolError(f"作業中のエディターの job {running} がある。waso_wait で完了を待ってから再起動する。")
    store.event(session, "server_restart", reason=reason)
    threading.Timer(RESTART_DELAY, exit_process).start()
    return f"{RESTART_DELAY:g} 秒後にサーバーを終了する。次のツールの呼出しかフックで、サーバーが起動する。"


def exit_process():
    # store.close() は、ほかのスレッドが Σ の接続を使っていると待ち続ける。2026-12-02 に、この待ちでプロセスが終了せず、
    # 次のサーバーが別のポートで起動した。閉じる処理を待つのは最大 2 秒にして、必ず終了する
    closer = threading.Thread(target=store.close, daemon=True)
    closer.start()
    closer.join(2)
    os._exit(0)


def plugin_handler(fn):
    def handler(session, agent, **args):
        try:
            return fn(session, agent, **args)
        except ValueError as e:
            raise ToolError(str(e))
    return handler


HANDLERS = {
    "waso_start": t_start, "waso_task": t_task, "waso_done": t_done, "waso_compose": t_compose,
    "waso_send": t_message("send"), "waso_post": t_message("post"), "waso_report": t_message("report"),
    "waso_status": t_status, "waso_inbox": t_inbox, "waso_review": t_review, "waso_rebut": t_rebut,
    "waso_verdict": t_verdict, "waso_judgment": t_judgment, "waso_state": t_state, "waso_decide": t_decide,
    "waso_wait": t_wait, "waso_rewrite": t_rewrite, "waso_restart": t_restart,
}

# 同じ管理システムを使うハーネスのツール（society/plugins.py）
for _name, (_desc, _props, _required) in plugins.tools().items():
    TOOLS[_name] = (_desc, schema(_props, _required))
HANDLERS.update({name: plugin_handler(fn) for name, fn in plugins.handlers().items()})
