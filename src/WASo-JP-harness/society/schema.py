"""状態 Σ の表、遷移の記録のトリガー、統計のビューの定義（SQL）。store.connect が作る。

式は docs/society/state-machine.md「記録」、docs/society/design-records.md、docs/society/stats.md にある。
"""

SCHEMA = """
CREATE TABLE IF NOT EXISTS sessions (
  id TEXT PRIMARY KEY, goal TEXT, started REAL, grant_stop INTEGER DEFAULT 0);
CREATE TABLE IF NOT EXISTS agents (
  id TEXT PRIMARY KEY, session TEXT, parent TEXT, role TEXT, name TEXT,
  state TEXT, context_id INTEGER, job_id INTEGER, started REAL, ended REAL);
CREATE TABLE IF NOT EXISTS launches (
  id INTEGER PRIMARY KEY, session TEXT, caller TEXT, type TEXT, name TEXT,
  token TEXT, agent_id TEXT, created REAL);
CREATE TABLE IF NOT EXISTS contexts (
  id INTEGER PRIMARY KEY, session TEXT, role TEXT, name TEXT, points TEXT,
  files TEXT, instruction TEXT, status TEXT, created REAL);
CREATE TABLE IF NOT EXISTS messages (
  id INTEGER PRIMARY KEY, session TEXT, conv TEXT, reply INTEGER, snd TEXT,
  rcv TEXT, act TEXT, content TEXT, state TEXT, round INTEGER, prev INTEGER,
  findings TEXT, delivered INTEGER DEFAULT 0, keep TEXT, created REAL);
CREATE TABLE IF NOT EXISTS reviews (
  id INTEGER PRIMARY KEY, session TEXT, owner TEXT, kind TEXT, paths TEXT,
  units TEXT, round INTEGER, state TEXT, findings TEXT, log TEXT, created REAL);
CREATE TABLE IF NOT EXISTS jobs (
  id INTEGER PRIMARY KEY, session TEXT, target TEXT, target_id INTEGER,
  round INTEGER, censor TEXT, state TEXT, planted TEXT, agent_id TEXT,
  findings TEXT, valid INTEGER, retry INTEGER DEFAULT 0, created REAL);
CREATE TABLE IF NOT EXISTS rebuttals (
  id INTEGER PRIMARY KEY, session TEXT, review_id INTEGER, round INTEGER,
  finding TEXT, reason TEXT, state TEXT, decision TEXT, judge_reason TEXT,
  agent_id TEXT, created REAL);
CREATE TABLE IF NOT EXISTS tasks (
  id INTEGER PRIMARY KEY, session TEXT, title TEXT, state TEXT, owner TEXT,
  created REAL);
CREATE TABLE IF NOT EXISTS instructions (
  id INTEGER PRIMARY KEY, session TEXT, text TEXT, state TEXT, created REAL);
CREATE TABLE IF NOT EXISTS reports (
  id INTEGER PRIMARY KEY, session TEXT, msg_id INTEGER, text TEXT, created REAL);
CREATE TABLE IF NOT EXISTS events (
  id INTEGER PRIMARY KEY, session TEXT, t REAL, kind TEXT, data TEXT);
CREATE TABLE IF NOT EXISTS chat_watch (
  session TEXT PRIMARY KEY, path TEXT, offset INTEGER, pending TEXT, accepted TEXT);
CREATE TABLE IF NOT EXISTS canaries (
  id INTEGER PRIMARY KEY, kind TEXT, censor TEXT, rule TEXT, text TEXT, quote TEXT,
  basis TEXT, reason TEXT, state TEXT, hits INTEGER DEFAULT 0, misses INTEGER DEFAULT 0,
  job_id INTEGER, created REAL);
CREATE TABLE IF NOT EXISTS transitions (
  id INTEGER PRIMARY KEY, session TEXT, at REAL, machine TEXT, object_id TEXT,
  from_state TEXT, to_state TEXT, event TEXT, actor TEXT);
CREATE TABLE IF NOT EXISTS context_versions (
  id INTEGER PRIMARY KEY, context_id INTEGER, version INTEGER, points TEXT, files TEXT,
  instruction TEXT, author TEXT, reverts INTEGER, created REAL);
CREATE TABLE IF NOT EXISTS trials (
  id INTEGER PRIMARY KEY, session TEXT, gui_version INTEGER, started REAL, ended REAL,
  sus REAL, tlx REAL, sa REAL, pass INTEGER, worse TEXT);
CREATE TABLE IF NOT EXISTS trial_tasks (
  id INTEGER PRIMARY KEY, trial INTEGER, task INTEGER, target TEXT, t_start REAL,
  t_end REAL, success INTEGER, errors INTEGER);
CREATE TABLE IF NOT EXISTS timings (
  id INTEGER PRIMARY KEY, trial INTEGER, row TEXT, seconds REAL, at REAL);
"""

# 統計のビュー。GET /api/stats が読む。式は docs/society/stats.md にある。
STATS = """
DROP VIEW IF EXISTS stats_editors;
CREATE VIEW stats_editors AS
  SELECT session, censor, COALESCE(json_extract(planted, '$.origin'), 'rule') AS origin,
         COUNT(*) AS jobs, SUM(valid) AS caught, COUNT(*) - SUM(valid) AS missed,
         ROUND(1.0 * SUM(valid) / COUNT(*), 3) AS catch_rate
  FROM jobs WHERE target IN ('msg', 'review') AND planted IS NOT NULL
    AND json_extract(planted, '$.generate') IS NULL AND state IN ('done', 'missed')
  GROUP BY session, censor, origin;
DROP VIEW IF EXISTS stats_judges;
CREATE VIEW stats_judges AS
  SELECT session, COALESCE(json_extract(canary, '$.origin'), 'rule') AS origin, COUNT(*) AS canaries,
         SUM(decision = '却下') AS rejected, SUM(decision = '認める') AS accepted,
         ROUND(1.0 * SUM(decision = '却下') / COUNT(*), 3) AS reject_rate
  FROM rebuttals WHERE canary_of IS NOT NULL AND decision IN ('認める', '却下')
  GROUP BY session, origin;
DROP VIEW IF EXISTS stats_rebuttals;
CREATE VIEW stats_rebuttals AS
  SELECT session, decision, COUNT(*) AS n FROM rebuttals
  WHERE canary_of IS NULL AND state = 'done' GROUP BY session, decision;
DROP VIEW IF EXISTS stats_canaries;
CREATE VIEW stats_canaries AS
  SELECT kind, censor, state, COUNT(*) AS n, SUM(hits) AS hits, SUM(misses) AS misses
  FROM canaries GROUP BY kind, censor, state;
DROP VIEW IF EXISTS stats_messages;
CREATE VIEW stats_messages AS
  SELECT session, state, COUNT(*) AS n, ROUND(AVG(round), 2) AS mean_round, MAX(round) AS max_round
  FROM messages GROUP BY session, state;
DROP VIEW IF EXISTS stats_reviews;
CREATE VIEW stats_reviews AS
  SELECT session, state, COUNT(*) AS n, ROUND(AVG(round), 2) AS mean_round, MAX(round) AS max_round
  FROM reviews GROUP BY session, state;
DROP VIEW IF EXISTS stats_agents;
CREATE VIEW stats_agents AS
  SELECT session, role, COUNT(*) AS n, ROUND(AVG(ended - started), 1) AS mean_seconds
  FROM agents GROUP BY session, role;
"""
STATS_VIEWS = ("stats_editors", "stats_judges", "stats_rebuttals", "stats_canaries", "stats_messages",
               "stats_reviews", "stats_agents")

JSON_COLUMNS = {"files", "findings", "paths", "units", "planted", "finding", "data", "points", "keep", "canary", "worse"}
# 後から足した列と、その型。古いデータベースにも足す。
ADDED_COLUMNS = (("messages", "keep", "TEXT"), ("reviews", "log", "TEXT"), ("reviews", "seen_round", "TEXT"),
                 ("chat_watch", "accepted", "TEXT"), ("rebuttals", "canary_of", "INTEGER"),
                 ("rebuttals", "canary", "TEXT"), ("rebuttals", "retry", "INTEGER DEFAULT 0"),
                 ("rebuttals", "valid", "INTEGER"))


# 遷移の記録 H を書くトリガーで追跡する列の集合 K：(表, 列, 状態機械 obj)（design-records.md「遷移の記録を書く 1 か所」）
TRACKED = (("agents", "state", "agent"), ("messages", "state", "msg"), ("tasks", "state", "task"),
           ("reviews", "state", "review"), ("jobs", "state", "job"), ("rebuttals", "state", "rebut"),
           ("contexts", "status", "ctx"))
# トリガーの中の時刻。SQLite の julianday を UNIX の秒にする
NOW = "((julianday('now') - 2440587.5) * 86400.0)"
RECORD = ("INSERT INTO transitions (session, at, machine, object_id, from_state, to_state, event, actor) "
          "VALUES ({session}, " + NOW + ", '{obj}', {key}, {old}, {new}, cause_event(), cause_actor());")


def transition_triggers():
    """K の要素ごとの INSERT と UPDATE のトリガーと、context_versions の版のトリガー。"""
    out = []
    for table, col, obj in TRACKED:
        out.append(f"CREATE TRIGGER IF NOT EXISTS h_{table}_insert AFTER INSERT ON {table} BEGIN "
                   + RECORD.format(session="NEW.session", obj=obj, key="CAST(NEW.id AS TEXT)", old="NULL",
                                   new=f"NEW.{col}") + " END;")
        out.append(f"CREATE TRIGGER IF NOT EXISTS h_{table}_update AFTER UPDATE OF {col} ON {table} "
                   f"WHEN OLD.{col} IS NOT NEW.{col} BEGIN "
                   + RECORD.format(session="NEW.session", obj=obj, key="CAST(NEW.id AS TEXT)", old=f"OLD.{col}",
                                   new=f"NEW.{col}") + " END;")
    out.append("CREATE TRIGGER IF NOT EXISTS h_context_versions_insert AFTER INSERT ON context_versions "
               "WHEN NEW.version >= 1 BEGIN "
               + RECORD.format(session="(SELECT session FROM contexts WHERE id = NEW.context_id)", obj="ctx",
                               key="CAST(NEW.context_id AS TEXT)", old="'版 ' || (NEW.version - 1)",
                               new="'版 ' || NEW.version") + " END;")
    return "\n".join(out)


# 版の行を持たないコンテクストに、今の内容の版 v0 を足す（design-records.md「追加する表」）
VERSION_ZERO = """
INSERT INTO context_versions (context_id, version, points, files, instruction, author, reverts, created)
  SELECT id, 0, points, files, instruction, role, NULL, created FROM contexts
  WHERE id NOT IN (SELECT context_id FROM context_versions);
"""
