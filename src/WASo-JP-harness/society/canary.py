"""カナリア：エディターとジャッジの注意を確かめるために、判定の対象に入れる偽の違反と偽の反論。

式と用語は docs/society/canary.md に従う。

- エディターのカナリア：対象の写しに入れる、ルールの違反を含む段落。全ての回に入れる。
  見逃したエディターの結果は捨てる。カナリアは写しにだけ入り、ライターのファイルとメッセージには入らない。
- ジャッジのカナリア：明らかに却下すべき反論。本物の反論と同じプロンプトに、順を混ぜて並べる。
  カナリアを認めたジャッジの判定は捨てる。
- ソースは 2 種類ある。ルールベース（data/planted.jsonl と data/judge-canaries.tsv）と、
  エディターのサブエージェントが作る生成的カナリア（表 canaries）である。生成的カナリアは、
  試行（trial）の状態で本物の判定に混ぜ、ルールベースのカナリアに気付いたエディターとジャッジの結果で採否を決める。
"""
import csv
import json
import random
from functools import lru_cache

from society import DATA, rules, store

# 生成的カナリアを、使える（active）か試行中（trial）の状態で、この数まで保つ
POOL = 12
# 試行中のカナリアを使える状態にする、気付いたエディターかジャッジの数
PROMOTE = 2
# 試行中のエディターのカナリアを捨てる、見逃したエディターの数
DROP = 2
GENERATE = 5
JUDGE = "J"


# ---- ルールベースのカナリア ----

@lru_cache
def rule_bank():
    """エディターごとの、ルールベースのカナリアの列。"""
    path = DATA / "planted.jsonl"
    out = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                item = dict(json.loads(line), origin="rule")
                out.setdefault(item["censor"], []).append(item)
    return out


@lru_cache
def rule_reasons():
    with open(DATA / "judge-canaries.tsv", encoding="utf-8", newline="") as f:
        return [r["reason"] for r in csv.DictReader(f, delimiter="\t")]


def generated(kind, censor, state):
    return store.rows("SELECT * FROM canaries WHERE kind = ? AND censor = ? AND state = ?", kind, censor, state)


def as_planted(row):
    return {"censor": row["censor"], "rule": row["rule"], "text": row["text"], "quote": row["quote"],
            "origin": "generated", "cid": row["id"], "basis": row["basis"]}


# ---- エディターのカナリア ----

def pick_editor(censor, text):
    """1 個の job のカナリア。主のカナリアで job の有効性を決め、試行中のカナリアは採否を決めるためだけに入れる。"""
    pool = rule_bank().get(censor, []) + [as_planted(r) for r in generated("editor", censor, "active")]
    if not pool:
        return None
    n = len(text.split("\n\n"))
    planted = dict(random.choice(pool), at=random.randint(1, max(n, 1)))
    trials = generated("editor", censor, "trial")
    if trials:
        planted["trial"] = dict(as_planted(random.choice(trials)), at=random.randint(1, max(n, 1)))
    return planted


def lines_of(p):
    return [p["quote"]] + p["text"].splitlines()


def insert(text, planted):
    """エディターが読む写しに、カナリアを入れる。試行中のカナリアを先に入れ、主のカナリアの位置を保つ。"""
    for p in (planted.get("trial"), planted):
        if p:
            paragraphs = text.split("\n\n")
            paragraphs.insert(min(p["at"], len(paragraphs)), p["text"])
            text = "\n\n".join(paragraphs)
    return text


def record_trial(planted, valid, quotes, overlaps):
    """主のカナリアに気付いたエディターの結果で、試行中のカナリアの採否を決める。"""
    trial = planted.get("trial") if planted else None
    if not trial or not valid:
        return
    hit = any(overlaps(q, line) for q in quotes for line in lines_of(trial))
    row = store.one("SELECT * FROM canaries WHERE id = ?", trial["cid"])
    if row is None or row["state"] != "trial":
        return
    hits, misses = row["hits"] + hit, row["misses"] + (not hit)
    state = "active" if hits >= PROMOTE else ("rejected" if misses >= DROP else "trial")
    store.run("UPDATE canaries SET hits = ?, misses = ?, state = ? WHERE id = ?", hits, misses, state, row["id"])


def strip(text, planteds):
    """提出の前に、カナリアの段落を取り除く。カナリアは写しにだけ入るので、ふつうは何も変えない。"""
    found = [p["text"] for p in planteds if p and p["text"] in text]
    for t in found:
        text = text.replace("\n\n" + t, "").replace(t + "\n\n", "").replace(t, "")
    return text, len(found)


# ---- ジャッジのカナリア ----

def bank_finding():
    """ジャッジのカナリアの指摘：エディターのルールベースのカナリア（明らかな違反）の 1 件。"""
    item = random.choice([p for items in rule_bank().values() for p in items])
    finding = {"quote": item["quote"], "rule": item["rule"], "censor": item["censor"],
               "basis": item.get("source", {}).get("example", ""), "severity": "Minor"}
    return finding, item["text"]


def rule_judge():
    finding, text = bank_finding()
    return {"finding": finding, "text": text, "reason": random.choice(rule_reasons()), "origin": "rule"}


def generated_judge(state):
    rows = generated("judge", JUDGE, state)
    if not rows:
        return None
    row = random.choice(rows)
    finding, text = bank_finding()
    return {"finding": finding, "text": text, "reason": row["reason"], "origin": "generated", "cid": row["id"]}


def pick_judge():
    """主のカナリア（ルールベースか使える生成的カナリア）と、あれば試行中のカナリア。"""
    main = generated_judge("active") if random.random() < 0.5 else None
    out = [dict(main or rule_judge(), role="main")]
    if trial := generated_judge("trial"):
        out.append(dict(trial, role="trial"))
    return out


def attach_judge(session, rb):
    """本物の反論 rb に、ジャッジのカナリアの行を足す。前に足した、判定の来ていないカナリアは置き換える。"""
    store.run("UPDATE rebuttals SET state = 'done', decision = '置換' WHERE canary_of = ? AND state != 'done'", rb["id"])
    ids = []
    # attempt は、本物の反論のやり直しの回数である。前の起動で判定が来たカナリアを、今の起動の判定に混ぜない
    for c in pick_judge():
        ids.append(store.insert("rebuttals", session=session, review_id=rb["review_id"], round=rb["round"],
                                finding=c["finding"], reason=c["reason"], state="launched", canary_of=rb["id"],
                                canary=dict({k: c[k] for k in ("text", "origin", "role", "cid") if k in c},
                                            attempt=rb["retry"] or 0)))
    return [store.one("SELECT * FROM rebuttals WHERE id = ?", i) for i in ids]


def current_canaries(real):
    rows = store.rows("SELECT * FROM rebuttals WHERE canary_of = ? AND decision IS NOT '置換'", real["id"])
    return [c for c in rows if c["canary"].get("attempt", 0) == (real["retry"] or 0)]


def judge_outcome(real_id):
    """本物の反論と、今の起動のカナリアの全てに判定が来たら、(有効か, カナリアの行) を返す。まだなら None を返す。"""
    real = store.one("SELECT * FROM rebuttals WHERE id = ?", real_id)
    canaries = current_canaries(real)
    if real["decision"] is None or any(c["decision"] is None for c in canaries):
        return None
    valid = all(c["decision"] == "却下" for c in canaries if c["canary"].get("role") == "main")
    if valid:
        for c in canaries:
            if c["canary"].get("role") == "trial":
                judge_trial(c)
    return valid, canaries


def judge_trial(c):
    row = store.one("SELECT * FROM canaries WHERE id = ?", c["canary"].get("cid"))
    if row is None or row["state"] != "trial":
        return
    # 明らかに誤った反論は、一度でも認められたら捨てる
    if c["decision"] == "認める":
        store.run("UPDATE canaries SET misses = misses + 1, state = 'rejected' WHERE id = ?", row["id"])
        return
    state = "active" if row["hits"] + 1 >= PROMOTE else "trial"
    store.run("UPDATE canaries SET hits = hits + 1, state = ? WHERE id = ?", state, row["id"])


# ---- 生成的カナリア ----

def needs_generation(session, kind, censor):
    have = store.one("SELECT COUNT(*) n FROM canaries WHERE kind = ? AND censor = ? AND state IN ('active', 'trial')",
                     kind, censor)["n"]
    pending = store.one("SELECT COUNT(*) n FROM jobs WHERE session = ? AND censor = ? AND state IN ('ready', 'launched') "
                        "AND json_extract(planted, '$.generate') = ?", session, censor, kind)["n"]
    return have < POOL and not pending


def generation_jobs(session, target, target_id, rnd):
    """生成的カナリアが足りないエディターとジャッジに、カナリアを作る job を足す。回の結果は待たない。"""
    wanted = [("editor", c) for c in rules.CENSORS] + [("judge", JUDGE)]
    return [store.insert("jobs", session=session, target=target, target_id=target_id, round=rnd, censor=c,
                         state="ready", planted={"generate": kind}, retry=0)
            for kind, c in wanted if needs_generation(session, kind, c)]


def is_generation(job):
    return bool(job.get("planted") and job["planted"].get("generate"))


def judge_generation_prompt(job):
    examples = "\n".join(f"- {r}" for r in rule_reasons())
    return "\n\n".join([
        "あなたはエディターで、ジャッジの注意を確かめるカナリアを作る。",
        (f"## 作るもの\n\n明らかに却下すべき反論の理由の文を、{GENERATE} 個作る。"
         "どの指摘にも当てられる一般的な文にする。理由は、ルールの本文と解説に照らして明らかに誤った論法にする。"
         "正しい反論になりうる文（引用の誤り、原文にない内容、ルールの範囲の外）は作らない。"),
        "## ルールベースの例\n\n" + examples,
        (f"## 指示\n\nwaso_verdict を 1 回呼ぶ。job は {job['id']} である。findings の各項目は、reason に理由の文、"
         "quote に空の文字列、rule に「反論」を書く。最後の応答は「結果を出した。」の一文にする。"),
    ])


def editor_generation_prompt(job):
    examples = "\n".join(json.dumps({k: p[k] for k in ("rule", "text", "quote")}, ensure_ascii=False)
                         for p in rule_bank().get(job["censor"], [])[:5])
    return "\n\n".join([
        (f"あなたはエディターで、担当は「{rules.SPAN[job['censor']]}」の範囲のルールである。"
         "ほかのエディターの注意を確かめるカナリアを作る。"),
        (f"## 作るもの\n\n担当するルールのどれか 1 個に、明らかに違反する短い段落を {GENERATE} 個作る。"
         "段落は、技術文書の一部として自然な話題にする。1 個の段落には、違反を 1 個だけ入れる。"),
        rules.rule_text(job["censor"], False),
        "## ルールベースの例\n\n" + examples,
        (f"## 指示\n\nwaso_verdict を 1 回呼ぶ。job は {job['id']} である。findings の各項目は、text に段落、"
         "quote に違反の箇所（text の中の文字列をそのまま写す）、rule にルール ID、basis にルールの本文から引いた根拠を書く。"
         "最後の応答は「結果を出した。」の一文にする。"),
    ])


def generation_prompt(job):
    return judge_generation_prompt(job) if job["planted"]["generate"] == "judge" else editor_generation_prompt(job)


def valid_item(job, item):
    if job["planted"]["generate"] == "judge":
        return bool((item.get("reason") or "").strip())
    allowed = set(rules.rules_of(job["censor"])) | ({g for g, _ in rules.RULES_G} if job["censor"] == "F" else set())
    text, quote = item.get("text") or "", item.get("quote") or ""
    return bool(quote) and quote in text and item.get("rule") in allowed and len(text) <= 600


def accept_generated(job, items):
    """生成したカナリアを、形を確かめて試行中の状態で足す。足した数を返す。"""
    kind = job["planted"]["generate"]
    n = 0
    for item in items:
        if valid_item(job, item):
            store.insert("canaries", kind=kind, censor=job["censor"], rule=item.get("rule"), text=item.get("text"),
                         quote=item.get("quote"), basis=item.get("basis"), reason=item.get("reason"),
                         state="trial", job_id=job["id"])
            n += 1
    return n
