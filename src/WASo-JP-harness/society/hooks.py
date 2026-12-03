"""フックのイベントの処理（formalization.md の「フックと強制」の表）。

handle は、Claude Code のフックの出力の JSON を dict で返す。空の dict は「何もしない」である。
ソサエティーに登録されていないセッションのイベントは、全て素通しにする。
"""
import hashlib
import re
import sqlite3
import time

from society import (
    MAIN,
    canary,
    censor,
    chat,
    compose,
    guard,
    plugins,
    store,
    tools,
)

PROTECTED = (".claude/", ".claude\\", "WASo-JP-harness", "WASo-organize-harness", "WAISO-harness")
WRITE_WORDS = (">", "rm ", "mv ", "cp ", "sed -i", "tee ", "Set-Content", "Out-File", "Remove-Item",
               "Move-Item", "Copy-Item", "python -c", "node -e", "git checkout", "git restore")
SOCIETY_AGENTS = {"waso-writer": "ライター", "waso-censor": "エディター", "waso-judge": "ジャッジ"}
NOT_APPROVED = "（校正中）"
CHAT_REWRITE = ("人間に向けた文の決まりに違反した。違反した文を正しい日本語と敬語で書き直して、チャットに書く。"
                "同じ文を waso_rewrite の text に渡して校閲を受けてから、ツールを呼び直す。")
STOP_RULE = ("人間が管理 GUI で「終了を許可」にするまで、応答を終えない。人間に決めてもらうことは AskUserQuestion で聞く。"
             "サブエージェントの結果や人間の指示を待つときは、waso_wait を呼ぶ。")


def tool_base(name):
    return name.rsplit("__", 1)[-1] if name.startswith("mcp__") else name


def pre(decision, reason=None, updated=None):
    out = {"hookEventName": "PreToolUse", "permissionDecision": decision}
    if reason:
        out["permissionDecisionReason"] = reason
    if updated is not None:
        out["updatedInput"] = updated
    return {"hookSpecificOutput": out}


def context(event, text):
    return {"hookSpecificOutput": {"hookEventName": event, "additionalContext": text}} if text else {}


def digest(text):
    return hashlib.sha256((text or "").encode("utf-8")).hexdigest()[:16]


def handle(p):
    """フックのイベントを処理する。この処理が起こす遷移の記録の e はイベントとツールの名前、actor は呼び手である。"""
    session = p.get("session_id")
    event = p.get("hook_event_name")
    agent = p.get("agent_id") or "o"
    name = tool_base(p.get("tool_name", ""))
    with store.cause(f"{event}:{name}" if name else event, tools.name_of(session, agent)):
        return dispatch(p, session, event, agent, name)


def dispatch(p, session, event, agent, name):
    registered = store.one("SELECT id FROM sessions WHERE id = ?", session) is not None
    if registered and (out := society_checks(p, session, event, agent, name)):
        return out
    # 管理システムのツールは、society の waso_ とハーネスの waiso_ などである。サーバーの名前 waso で見分ける。
    if event == "PreToolUse" and (p.get("tool_name", "").startswith("mcp__waso__") or name.startswith("waso_")):
        return pre_waso(session, agent, name, p.get("tool_input") or {})
    if not registered:
        return {}
    fn = HANDLERS.get(event)
    return fn(session, agent, name, p) if fn else {}


def society_checks(p, session, event, agent, name):
    """登録したセッションの、ほかの行より先に行う判定：形 A、書き直しの校閲、チャットの監視。止めないときは None。"""
    # 形 A（formalization.md「フックと強制」、design-guard.md「呼び出す順序」）
    if event == "PreToolUse" and (reason := guard.guard_pre(session, agent, p.get("tool_name", ""),
                                                             p.get("tool_input") or {})):
        return pre("deny", reason)
    return main_checks(p, session, event, name) if agent == "o" else None


def main_checks(p, session, event, name):
    """メインエージェントの書き直しの校閲と、チャットの監視。"""
    if event == "PreToolUse" and name == "waso_rewrite":
        return rewrite(session, p.get("tool_input") or {})
    # ToolSearch は、waso_rewrite を読み込むために使う。止めると、書き直しを渡す手段がなくなる。
    if event in ("PreToolUse", "Stop") and name != "ToolSearch":
        return watch_chat(session, event, name, p) or None
    return None


# ---- 人間に向けた文 ----

def watch_chat(session, event, name, p):
    """メインエージェントのチャットと AskUserQuestion を校閲し、違反があれば、書き直すまで止める。"""
    extra = chat.question_text(p.get("tool_input") or {}) if name == "AskUserQuestion" else ""
    found = chat.watch(session, p, extra)
    if not found:
        return {}
    store.event(session, "chat_reject", tool=name, findings=found)
    reason = CHAT_REWRITE + "\n" + censor.format_findings(found)
    return pre("deny", reason) if event == "PreToolUse" else {"decision": "block", "reason": reason}


def rewrite(session, tool_input):
    """waso_rewrite の文を校閲する。会話の記録が遅れて書かれても、書き直しをその場で判定できる。"""
    found = chat.findings(tool_input.get("text", ""))
    if found:
        store.event(session, "chat_reject", tool="waso_rewrite", findings=found)
        return pre("deny", "書き直しの文にも違反がある。直して、チャットに書き、waso_rewrite を呼び直す。\n"
                   + censor.format_findings(found))
    chat.accept(session)
    store.event(session, "chat_rewrite")
    return pre("allow", updated=dict(tool_input, _agent="o", _session=session))


# ---- PreToolUse ----

KEEP_HINT = ("\n珍しい語と常用漢字表の外の漢字の指摘で、読み手に通じる語か固有名詞として残すものは、keep に並べて出し直す。"
             "弱いルールのエディターが判定する。")


def message_findings(name, tool_input):
    """送る前の強いルールの指摘。報告は、人間に向けた文の決まりでも校閲する。keep の語の指摘は除く。"""
    keep = set(tool_input.get("keep") or [])
    content = tool_input.get("content", "")
    human = chat.findings(content) if name == "waso_report" else []
    return human + [f for f in censor.strong_findings(content)
                    if not (f.get("rebuttable") and any(f["quote"] in k for k in keep))]


def pre_waso(session, agent, name, tool_input):
    found = message_findings(name, tool_input) if name in ("waso_send", "waso_post", "waso_report") else []
    if found:
        store.event(session, "strong_reject", agent=agent, tool=name, findings=found)
        hint = KEEP_HINT if any(f.get("rebuttable") for f in found) else ""
        return pre("deny", "強いルールの違反があるので、送る前に差し戻した。直して出し直す。\n"
                   + censor.format_findings(found) + hint)
    return pre("allow", updated=dict(tool_input, _agent=agent, _session=session))


# PYTHONPATH の値と、出力を捨てるか合わせるリダイレクトは、ファイルに書き込まないので、判定から除く
HARMLESS = re.compile(r"""PYTHONPATH=("[^"]*"|'[^']*'|\S+)|\$env:PYTHONPATH\s*=\s*("[^"]*"|'[^']*'|\S+)|\d?>&\d|\d?>\s*(/dev/null|\$null)""")


def protected_file(ti):
    path = (ti.get("file_path") or ti.get("notebook_path") or "").replace("\\", "/")
    return any(k.replace("\\", "/") in path for k in PROTECTED)


def protected_command(ti):
    cmd = HARMLESS.sub("", ti.get("command", ""))
    return any(k in cmd for k in PROTECTED) and any(w in cmd for w in WRITE_WORDS)


def protected_write(name, ti):
    """サブエージェントが、フックとスキルのファイルに書くか。書くなら拒否の理由を返す。"""
    if name in ("Edit", "Write", "NotebookEdit", "MultiEdit") and protected_file(ti):
        return "フックとスキルのファイルは、サブエージェントが変えない。"
    if name in ("Bash", "PowerShell") and protected_command(ti):
        return "フックとスキルのファイルに書き込むコマンドは、サブエージェントが使わない。"
    return None


def on_pre(session, agent, name, p):
    ti = p.get("tool_input") or {}
    if name == "Agent":
        return pre_agent(session, agent, ti)
    if name == "SendMessage":
        return pre("deny", "エージェントの間の通信は waso_send で送る。")
    if agent != "o" and (reason := protected_write(name, ti)):
        return pre("deny", reason)
    return {}


def pre_agent(session, agent, ti):
    kind = ti.get("subagent_type", "")
    prompt = ti.get("prompt", "")
    if kind not in SOCIETY_AGENTS:
        return pre("deny", "ソサエティーの中では、waso-writer、waso-censor、waso-judge を起動する。")
    m = re.search(r"\b(ctx|job|rebut):(\d+)\b", prompt)
    want = {"waso-writer": "ctx", "waso-censor": "job", "waso-judge": "rebut"}[kind]
    if not m or m.group(1) != want:
        return pre("deny", f"{kind} のプロンプトには「{want}:ID」を書く。")
    token, key = m.group(1), int(m.group(2))
    prompt_of = {"ctx": launch_writer, "job": launch_editor, "rebut": launch_judge}[token]
    text, label = prompt_of(session, key)
    if text is None:
        return pre("deny", label)
    caller = tools.name_of(session, agent)
    store.insert("launches", session=session, caller=caller, type=kind, name=label,
                 token=f"{token}:{key}|{digest(text)}")
    store.event(session, "launch", caller=caller, type=kind, name=label)
    return pre("allow", updated=dict(ti, prompt=text, description=label))


# 起動の関数は、(プロンプト, 名前) か、拒否するとき (None, 理由) を返す

def launch_writer(session, key):
    ctx = store.one("SELECT * FROM contexts WHERE id = ? AND session = ?", key, session)
    if ctx is None or ctx["status"] != "draft":
        return None, f"コンテクスト {key} は起動の前の状態にない。waso_compose で作り直す。"
    text = compose.text_of(ctx)
    store.update("contexts", key, status="sent")
    return text, ctx["name"]


def launch_editor(session, key):
    job = store.one("SELECT * FROM jobs WHERE id = ? AND session = ?", key, session)
    if job is None or not (job["state"] == "ready" or (job["state"] == "launched" and stale(session, "job", key))):
        return None, f"job {key} は起動を待つ状態にない。エディターは回ごとに新しく起動する。"
    text = censor.job_prompt(job)
    store.update("jobs", key, state="launched")
    return text, f"エディター {job['censor']}-{key}"


def launch_judge(session, key):
    rb = store.one("SELECT * FROM rebuttals WHERE id = ? AND session = ? AND canary_of IS NULL", key, session)
    if rb is None or not (rb["state"] == "ready"
                          or (rb["state"] in ("launched", "judged") and stale(session, "rebut", key))):
        return None, f"反論 {key} は判定を待つ状態にない。"
    store.update("rebuttals", key, state="launched", decision=None, judge_reason=None)
    return censor.judge_prompt(rb, canary.attach_judge(session, rb)), f"ジャッジ-{key}"


# ---- PostToolUse ----

def on_post(session, agent, name, p):
    notes = []
    if name == "Agent":
        bind_launch(session, agent, p)
        kind = (p.get("tool_input") or {}).get("subagent_type")
        if kind in ("waso-censor", "waso-judge"):
            # エディターとジャッジの結果は管理システムを通してライターに返す。
            # 最後の応答をそのままライターに見せると、埋め込んだ違反への指摘がライターに届く。
            return {"hookSpecificOutput": {
                "hookEventName": "PostToolUse",
                "updatedToolOutput": "結果は管理システムに届いた。waso_status で、回の結果と次の操作を確かめる。",
                "additionalContext": "\n\n".join(inbox_notes(session, agent))}}
    if name in ("Edit", "Write", "MultiEdit"):
        path = (p.get("tool_input") or {}).get("file_path", "")
        if path.endswith((".md", ".qmd")):
            try:
                with open(path, encoding="utf-8") as f:
                    found = censor.strong_findings(f.read())
            except OSError:
                found = []
            if found:
                notes.append(f"{path} の強いルールの指摘：\n" + censor.format_findings(found))
    notes += plugins.hook_notes(name, p.get("tool_input") or {})
    notes += inbox_notes(session, agent)
    return context("PostToolUse", "\n\n".join(notes))


def inbox_notes(session, agent):
    notes = []
    msgs = tools.deliver(session, agent)
    if msgs:
        notes.append("新しいメッセージ：\n" + "\n".join(msgs))
    if agent == "o":
        ins = store.rows("SELECT * FROM instructions WHERE session = ? AND state = 'queued' ORDER BY id", session)
        for i in ins:
            store.update("instructions", i["id"], state="delivered")
        if ins:
            notes.append("人間からの指示（管理 GUI）：\n" + "\n".join(f"- {i['text']}" for i in ins))
        waiting = store.rows("SELECT * FROM messages WHERE session = ? AND state = '確認待ち' "
                             "AND snd != ? AND delivered = 0 ORDER BY id", session, MAIN)
        for m in waiting:
            store.update("messages", m["id"], delivered=2)
        if waiting:
            notes.append("4 回の検閲で指摘が残ったか、エディターが見逃したメッセージ（確認待ち）。"
                         "指摘を読み、waso_decide か waso_status(message=ID, decision=\"approve\" か \"reject\") で決める：\n"
                         + "\n\n".join(f"[{m['id']}] {m['snd']}→{m['rcv']}：{m['content']}\n指摘：\n"
                                       + censor.format_findings(m["findings"]) for m in waiting))
    return notes


RELAUNCH_AFTER = 600


def stale(session, token, key):
    """起動から RELAUNCH_AFTER 秒を過ぎても結果のない job と反論は、起動し直せる。

    起動が失敗すると（同時に動かせる数の上限など）、状態は「launched」のまま残る。
    SubagentStart は種類の同じ最も古い起動に付くので、起動の記録からは失敗を見分けられない。
    遅れて届いた元の結果は、受け付けの状態の検査で断られる。
    """
    row = store.one("SELECT created FROM launches WHERE session = ? AND token LIKE ? ORDER BY id DESC",
                    session, f"{token}:{key}|%")
    return row is None or time.time() - row["created"] > RELAUNCH_AFTER


def bind_launch(session, agent, p):
    ti, resp = p.get("tool_input") or {}, p.get("tool_response") or {}
    child = resp.get("agentId") if isinstance(resp, dict) else None
    d = digest(ti.get("prompt", ""))
    row = store.one("SELECT * FROM launches WHERE session = ? AND token LIKE ? ORDER BY id DESC", session, f"%|{d}")
    if row is None or not child:
        return
    store.update("launches", row["id"], agent_id=child)
    if not add_agent(session, child, row):
        kind, key = row["token"].split("|")[0].split(":")
        store.update("agents", child, parent=parent_id(session, row["caller"]), name=row["name"],
                     context_id=int(key) if kind == "ctx" else None, job_id=int(key) if kind != "ctx" else None)


def parent_id(session, caller_name):
    if caller_name == MAIN:
        return f"o:{session}"
    r = store.one("SELECT id FROM agents WHERE session = ? AND name = ?", session, caller_name)
    return r["id"] if r else None


def add_agent(session, agent_id, launch):
    """足せたら真を返す。SubagentStart と Agent の PostToolUse は同時に届くので、先に届いた方が足す。"""
    token = launch["token"].split("|")[0]
    kind, key = token.split(":")
    try:
        store.insert("agents", id=agent_id, session=session, parent=parent_id(session, launch["caller"]),
                     role=SOCIETY_AGENTS[launch["type"]], name=launch["name"], state="作業中",
                     context_id=int(key) if kind == "ctx" else None, job_id=int(key) if kind != "ctx" else None,
                     started=time.time())
    except sqlite3.IntegrityError:
        return False
    return True


# ---- エージェントの開始と終了 ----

def on_subagent_start(session, agent, name, p):
    kind = p.get("agent_type", "")
    if kind not in SOCIETY_AGENTS or store.one("SELECT id FROM agents WHERE id = ?", agent):
        return {}
    row = store.one("SELECT * FROM launches WHERE session = ? AND type = ? AND agent_id IS NULL "
                    "ORDER BY id LIMIT 1", session, kind)
    if row:
        store.update("launches", row["id"], agent_id=agent)
        add_agent(session, agent, row)
    return {}


def writer_unfinished(session, me):
    waiting = store.rows("SELECT id FROM messages WHERE session = ? AND snd = ? AND state = '検閲中'", session, me["name"])
    open_rv = store.rows("SELECT id, state FROM reviews WHERE session = ? AND owner = ? "
                         "AND state IN ('検閲中', '対応中', '強いルールで差戻し')", session, me["name"])
    if not (waiting or open_rv):
        return None
    items = [tools.message_status(m["id"]) for m in waiting] + [tools.review_status(r["id"]) for r in open_rv]
    return "検閲かレビューが終わっていない。\n\n" + "\n\n".join(items)


def editor_unfinished(session, me):
    # 並行して起動したエディターは、起動の順と開始の順が入れ替わることがある。
    # 結果を出したかは、job の番号ではなく、結果を出したエージェントの ID で確認する。
    if store.one("SELECT id FROM jobs WHERE agent_id = ?", me["id"]) is None:
        return "プロンプトの job の番号で waso_verdict を呼んでから終える。"
    return None


def judge_unfinished(session, me):
    left = undecided(me)
    return f"rebuttal {'、'.join(map(str, left))} にも waso_judgment を呼んでから終える。" if left else None


UNFINISHED = {"ライター": writer_unfinished, "エディター": editor_unfinished, "ジャッジ": judge_unfinished}


def on_subagent_stop(session, agent, name, p):
    me = store.one("SELECT * FROM agents WHERE id = ?", agent)
    if me is None:
        return {}
    check = UNFINISHED.get(me["role"])
    if check and (reason := check(session, me)):
        return {"decision": "block", "reason": reason}
    store.update("agents", agent, state="終了", ended=time.time())
    return {}


def undecided(me):
    """ジャッジのプロンプトに並べた反論（本物とカナリア）のうち、判定がまだ来ていないものの番号。"""
    key = me.get("job_id")
    if key is None:
        return []
    return [r["id"] for r in store.rows("SELECT id FROM rebuttals WHERE (id = ? OR canary_of = ?) AND state = 'launched' "
                                        "AND decision IS NULL", key, key)]


def on_stop(session, agent, name, p):
    s = store.one("SELECT * FROM sessions WHERE id = ?", session)
    if s["grant_stop"]:
        return {}
    notes = inbox_notes(session, "o")
    if notes:
        return {"decision": "block", "reason": "\n\n".join(notes)}
    # 終了は、人間が管理 GUI で許可したときだけである。待つときも応答を終えず、waso_wait で待つ。
    reasons = []
    running = tools.running_agents(session)
    if running:
        reasons.append("作業中のサブエージェント：" + "、".join(running) + "。結果は waso_wait で待つ。")
    tasks = store.rows("SELECT * FROM tasks WHERE session = ? AND state NOT IN ('完了', '取下げ')", session)
    if tasks:
        reasons.append("閉じていないタスク：\n" + "\n".join(f"- {t['id']} {t['title']}（{t['state']}）" for t in tasks))
    pending = store.rows("SELECT id FROM jobs WHERE session = ? AND state IN ('ready', 'launched')", session)
    if pending:
        reasons.append(f"結果を待っているエディターの job が {len(pending)} 件ある。")
    last = (p.get("last_assistant_message") or "").strip()
    if last and not approved(session, last):
        reasons.append("最後の応答は、承認された報告と一致しない。報告は waso_report で検閲を通し、承認された文をそのまま書く。")
    return {"decision": "block", "reason": "\n\n".join(reasons + [STOP_RULE])}


def approved(session, text):
    norm = re.sub(r"\s+", "", text)
    return any(re.sub(r"\s+", "", r["text"]) == norm
               for r in store.rows("SELECT text FROM reports WHERE session = ?", session))


def on_display(session, agent, name, p):
    text = next((p[k] for k in ("content", "text", "message", "display_content") if isinstance(p.get(k), str)), None)
    if text is None or agent != "o":
        return {}
    norm = re.sub(r"\s+", "", text)
    reports = [re.sub(r"\s+", "", r["text"]) for r in store.rows("SELECT text FROM reports WHERE session = ?", session)]
    if norm and any(norm in r for r in reports):
        return {}
    return {"hookSpecificOutput": {"hookEventName": "MessageDisplay", "displayContent": NOT_APPROVED}}


def end_notified(session, text):
    """終わりの通知を受けたサブエージェントを終了にする。SubagentStop の差し戻しの後も、通知は届く。"""
    for m in re.finditer(r"<task-id>([^<]+)</task-id>.*?<status>(completed|killed|failed)</status>", text, re.DOTALL):
        store.run("UPDATE agents SET state = '終了', ended = ? WHERE id = ? AND session = ? AND state = '作業中'",
                  time.time(), m.group(1).strip(), session)


def on_prompt(session, agent, name, p):
    text = p.get("prompt", "")
    # サブエージェントの終わりの通知も、ユーザーのターンとして届く。人間の入力と分けて記録する。
    if text.lstrip().startswith(("<agent-message", "<task-notification")):
        store.event(session, "agent_notice", text=text[:200])
        end_notified(session, text)
        return {}
    store.insert("instructions", session=session, text=text, state="delivered")
    store.event(session, "human_prompt", text=text)
    # 終了の許可は、許可した後の 1 回の終わりに使う。人間が新しく指示したら、許可を取り消す。
    store.run("UPDATE sessions SET grant_stop = 0 WHERE id = ?", session)
    return {}


def on_config(session, agent, name, p):
    return {"decision": "block", "reason": "ソサエティーの作業中は、設定とフックを変えない。"}


HANDLERS = {
    "PreToolUse": on_pre, "PostToolUse": on_post, "SubagentStart": on_subagent_start,
    "SubagentStop": on_subagent_stop, "Stop": on_stop, "MessageDisplay": on_display,
    "UserPromptSubmit": on_prompt, "ConfigChange": on_config,
}
