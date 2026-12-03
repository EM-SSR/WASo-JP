"""Σ から図 g_h(M)（mermaid のフローチャート）とテキスト g_o(M) を作る。

エージェントごとに subgraph を作り、その中に自分が起動したエージェントを置く。
実線の辺は起動、点線の辺はメッセージである。
"""
import re
from collections import Counter

from society import store

CLASS = {"作業中": "working", "検閲待ち": "waiting", "起動": "working", "終了": "ended"}
EDGE_LIMIT = 60
GROUPED = ("エディター", "ジャッジ")


def node_id(agent_id):
    return "a_" + re.sub(r"[^0-9A-Za-z]", "_", agent_id)


def label(text):
    return text.replace('"', "'")


def agents_of(session):
    return store.rows("SELECT * FROM agents WHERE session = ? ORDER BY started", session)


def children_map(agents):
    kids = {}
    for a in agents:
        kids.setdefault(a["parent"], []).append(a)
    return kids


def mermaid(session):
    agents = agents_of(session)
    if not agents:
        return "flowchart TD\n  empty[\"まだエージェントがいない\"]"
    kids = children_map(agents)
    by_name = {a["name"]: a for a in agents}
    lines = ["flowchart TD"]

    def emit(a, depth):
        pad = "  " * depth
        ctx = f"<br/>ctx {a['context_id']}" if a["context_id"] else ""
        node = f'{pad}{node_id(a["id"])}["{label(a["name"])}<br/>{a["state"]}{ctx}"]:::{CLASS.get(a["state"], "working")}'
        sub = kids.get(a["id"], [])
        if not sub:
            lines.append(node)
            return
        lines.append(f'{pad}subgraph g_{node_id(a["id"])}["{label(a["name"])} が起動した"]')
        lines.append("  " + node)
        for c in sub:
            emit(c, depth + 1)
        lines.append(f"{pad}end")

    for root in kids.get(None, []):
        emit(root, 1)
    for a in agents:
        if a["parent"]:
            lines.append(f"  {node_id(a['parent'])} --> {node_id(a['id'])}")
    msgs = store.rows("SELECT * FROM messages WHERE session = ? AND act = 'send' ORDER BY id DESC LIMIT ?",
                      session, EDGE_LIMIT)
    for m in reversed(msgs):
        s, r = by_name.get(m["snd"]), by_name.get(m["rcv"])
        if s and r:
            lines.append(f'  {node_id(s["id"])} -. "{m["id"]}：{m["state"]}（{m["round"]}）" .-> {node_id(r["id"])}')
    lines += ["  classDef working fill:#dbeafe,stroke:#1d4ed8",
              "  classDef waiting fill:#fef3c7,stroke:#b45309",
              "  classDef ended fill:#e5e7eb,stroke:#6b7280"]
    return "\n".join(lines)


def text(session):
    agents = agents_of(session)
    kids = children_map(agents)
    out = ["## エージェント"]

    def walk(a, depth):
        out.append(f"{'  ' * depth}- {a['name']}（{a['role']}、{a['state']}"
                   + (f"、ctx {a['context_id']}" if a["context_id"] else "") + "）")
        # 終了したエディターとジャッジは、管理 GUI の図と同じく、親ごとに数だけを書く
        ended = Counter(c["role"] for c in kids.get(a["id"], []) if c["role"] in GROUPED and c["state"] == "終了")
        if ended:
            out.append(f"{'  ' * (depth + 1)}- 終了：" + "、".join(f"{r} {n} 体" for r, n in ended.items()))
        for c in kids.get(a["id"], []):
            if not (c["role"] in GROUPED and c["state"] == "終了"):
                walk(c, depth + 1)

    for root in kids.get(None, []):
        walk(root, 0)
    tasks = store.rows("SELECT * FROM tasks WHERE session = ? ORDER BY id", session)
    out.append("## タスク")
    out += [f"- {t['id']} {t['title']}（{t['state']}）" for t in tasks] or ["- なし"]
    open_msgs = store.rows("SELECT * FROM messages WHERE session = ? AND state IN ('検閲中', '差戻し', '確認待ち')", session)
    out.append("## 検閲の途中のメッセージ")
    out += [f"- {m['id']} {m['snd']}→{m['rcv']}（{m['state']}、{m['round']} 回目）" for m in open_msgs] or ["- なし"]
    open_rv = store.rows("SELECT * FROM reviews WHERE session = ? AND state NOT IN ('完了', '取下げ')", session)
    out.append("## 終わっていないレビュー")
    out += [f"- {r['id']} {r['owner']}（{r['state']}、{r['round']} 回目）" for r in open_rv] or ["- なし"]
    return "\n".join(out)
