"""人間に向けた文の校閲と、メインエージェントのチャットの監視。

人間に向けた文は、次の 3 種類である。エージェントの間の文は、ここで校閲しない。
- メインエージェントのチャットの、テキストのまとまり
- AskUserQuestion の質問と選択肢
- waso_report の報告

校閲は、textlint をチャットの設定（tools/check/.textlintrc.chat.json）で走らせる。設定は、強いルールの規則に、
言い換えと二重敬語の辞書（tools/check/prh-chat.yml、textlint-rule-prh）を加える。配布されたルールがない次の 3 個は、ここで判定する。
- latin：ラテン文字の語。コード、URL、data/latin-names.tsv の名前、数字を含む規格の番号は除く
- keigo-level：文末が常体の文と、最後の節に尊敬語、謙譲語、丁重語の形がない文（文化審議会答申「敬語の指針」第 2 章）
- demonstrative：指示語を 2 個以上持つ文。指す先が読み手に伝わらない

チャットの監視は、会話の記録（JSONL）を前回に読んだ位置から読む。新しいテキストのまとまりに違反があると、
次のツールの呼出しと応答の終わりを、違反のないまとまりで書き直すまで拒否する。
"""
import csv
import json
import re
import sys
import time
from functools import lru_cache
from pathlib import Path

from society import DATA, rarity, store, strong

# 文末の丁寧語の形。これで終わらない文は常体である。
POLITE_END = re.compile(r"(ます|ました|ません|ませんでした|です|でした|でしょう|ましょう|ください|くださいませ|ませ)[かねよ]?$")
# 尊敬語、謙譲語Ⅰ、謙譲語Ⅱ（丁重語）と、改まった語の形（敬語の指針 第 2 章）。
KEIGO = re.compile(r"いたし|致し|いただ|頂|申し|存じ|参り|拝|伺|承|(?<!と)おり|ござい|くださ|下さ|なさ|いらっしゃ|おっしゃ"
                   r"|召し|ご覧|になり|になっ|られ|差し上げ|かしこまり|よろし|いかが")
LATIN = re.compile(r"[A-Za-z][A-Za-z0-9+#.\-]*")
SENTENCE = re.compile(r"[^。？！?!\n]*[。？！?!]")
TRAILING = re.compile(r"[（(][^（）()]*[）)]$|[」』]$")
UNITS = {"B", "KB", "MB", "GB", "TB", "ms", "s", "h", "mm", "cm", "m", "kg"}
DEMONSTRATIVE = re.compile(r"その|この|それ|これ|あの|あれ")
DEMONSTRATIVE_MAX = 2


@lru_cache
def latin_names():
    with open(DATA / "latin-names.tsv", encoding="utf-8", newline="") as f:
        return frozenset(r["name"] for r in csv.DictReader(f, delimiter="\t"))


def finding(check, quote, line, message):
    return {"rule": "人間に向けた文", "quote": quote, "line": line, "check": check, "message": message,
            "rebuttable": False}


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def latin(text):
    body = rarity.prose(text)
    names = latin_names()
    out = []
    for m in LATIN.finditer(body):
        word = m.group(0).rstrip(".-")
        if word in names or word in UNITS or any(c.isdigit() for c in word):
            continue
        out.append(finding("latin", word, line_of(text, m.start()),
                           "ラテン文字の語がある。日本語で書く。ファイル名やコマンドは `` で囲む"))
    return out


def predicate(sentence):
    """文の最後の節。文末の括弧と、閉じかぎ括弧は除く。"""
    s = sentence.strip().rstrip("。？！?!")
    while (t := TRAILING.sub("", s).rstrip()) != s:
        s = t
    return s.rsplit("、", 1)[-1]


def keigo(text):
    body = rarity.prose(text)
    out = []
    for m in SENTENCE.finditer(body):
        sentence = m.group(0).strip()
        if not re.search(r"[ぁ-ゖ]", sentence):
            continue
        end, line = predicate(sentence), line_of(text, m.start())
        if not POLITE_END.search(end):
            out.append(finding("keigo-level", sentence, line, "文末が常体である。尊敬語か謙譲語を使った敬体で書く"))
        elif not KEIGO.search(end):
            out.append(finding("keigo-level", sentence, line,
                               "文末が丁寧語だけである。自分の行為は謙譲語、相手の行為は尊敬語で書く"))
    return out


def demonstratives(text):
    """指示語（その、この、それ、これ、あの、あれ）を 2 個以上持つ文。指す先を名詞で書く（ユーザーの指示、2026-11-29）。"""
    body = rarity.prose(text)
    out = []
    for m in SENTENCE.finditer(body):
        found = DEMONSTRATIVE.findall(m.group(0))
        if len(found) >= DEMONSTRATIVE_MAX:
            out.append(finding("demonstrative", m.group(0).strip(), line_of(text, m.start()),
                               f"指示語が {len(found)} 個ある（{'、'.join(found)}）。指す先を、具体的な名詞で書く"))
    return out


def findings(text):
    """人間に向けた文の、全ての違反。珍しい語の検査は、keep で残せないので除く。"""
    try:
        found = [f for f in strong.lint(text, chat=True) if not f.get("rebuttable")]
    except RuntimeError as e:
        # textlint が動かないときも、ほかの検査は行う。所見にすると、書き直しても拒否が続くので、ログに書く。
        print(f"chat：textlint を実行できなかった：{e}", file=sys.stderr, flush=True)
        found = []
    found += strong.prohibited(text) + latin(text) + keigo(text) + demonstratives(text)
    return sorted(found, key=lambda f: f["line"])


def question_text(tool_input):
    parts = []
    for q in tool_input.get("questions") or []:
        parts.append(q.get("question", ""))
        parts += [f"{o.get('label', '')}\n{o.get('description', '')}" for o in q.get("options") or []]
    return "\n\n".join(parts)


# ---- 会話の記録の監視 ----

def state(session):
    return store.one("SELECT * FROM chat_watch WHERE session = ?", session)


def save(session, path, offset, pending, accepted=None):
    s = state(session)
    accepted = accepted or (s["accepted"] if s else None)
    store.run("INSERT OR REPLACE INTO chat_watch (session, path, offset, pending, accepted) VALUES (?, ?, ?, ?, ?)",
              session, path, offset, json.dumps(pending, ensure_ascii=False) if pending else None, accepted)


def accept(session):
    """waso_rewrite で受け付けた書き直し。この時刻より前に書かれたまとまりは、書き直されたものとみなす。"""
    s = state(session)
    t = time.time()
    now = time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(t)) + f".{int(t * 1000) % 1000:03d}Z"
    save(session, s["path"] if s else "", s["offset"] if s else 0, None, now)


def text_blocks(raw, after=None):
    """JSONL の行の列から、メインエージェントのテキストのまとまりを順に返す。after より前の行は除く。"""
    entries = [e for e in map(parse_line, raw.splitlines()) if main_entry(e, after)]
    return [text for e in entries for text in texts_of(e)]


def parse_line(line):
    try:
        return json.loads(line)
    except ValueError:
        return None


def main_entry(entry, after):
    """メインエージェントの応答の行で、after より後の行か。時刻は UTC の ISO 8601 の文字列なので、文字列の大小で比べる。"""
    if not entry or entry.get("type") != "assistant" or entry.get("isSidechain"):
        return False
    return not (after and entry.get("timestamp", "") <= after)


def texts_of(entry):
    content = (entry.get("message") or {}).get("content") or []
    return [c["text"] for c in content if isinstance(c, dict) and c.get("type") == "text" and c.get("text")]


def read_new(session, path):
    """前回に読んだ位置から後の、完結した行のテキストのまとまり。初めて読む記録は、末尾から読む。"""
    file = Path(path)
    if not file.is_file():
        return [], None
    s = state(session)
    size = file.stat().st_size
    offset = s["offset"] if s and s["path"] == path and s["offset"] <= size else size
    with file.open("rb") as f:
        f.seek(offset)
        raw = f.read()
    end = raw.rfind(b"\n") + 1
    return text_blocks(raw[:end].decode("utf-8", errors="replace"), s["accepted"] if s else None), offset + end


def watch(session, p, extra=""):
    """新しいテキストのまとまりを校閲する。違反か、書き直しを待つ違反があれば、その所見を返す。"""
    s = state(session)
    blocks, offset = read_new(session, p.get("transcript_path") or "")
    last = (p.get("last_assistant_message") or "").strip()
    if last and last not in blocks:
        blocks.append(last)
    pending = judge_blocks(json.loads(s["pending"]) if s and s["pending"] else None, blocks)
    # AskUserQuestion の文は、書き直しのまとまりではないので、前の違反を消さない
    if extra.strip():
        pending = (pending or []) + findings(extra) or None
    path, offset = where_read(s, p, offset)
    save(session, path, offset, pending)
    return pending


def where_read(s, p, offset):
    """読み終えた位置。新しい行がなければ、前に読んだ位置のままにする。"""
    if offset is not None:
        return p["transcript_path"], offset
    return (s["path"], s["offset"]) if s else ("", 0)


def judge_blocks(pending, blocks):
    """会話の記録は、ツールの呼出しより遅れて書かれることがある。そのため、違反のまとまりと書き直しのまとまりが、
    一度に現れることがある。まとまりを順に校閲し、後のまとまりに違反がなければ、前の違反は書き直されたとみなす。"""
    for text in blocks:
        if text.strip():
            pending = findings(text) or None
    return pending
