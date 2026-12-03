"""日程のファイル（MSPDI、XER、PMXML）を MPXJ で読み、TPL と同じ形の JSON を返す。uv の環境で走らせる。

使い方：python schedule.py ファイル
時刻は、プロジェクトの開始からの日数である。開始の作業は、先行がなく最も早く始まる作業、終了の作業は、後続がなく
最も遅く終わる作業である。要約の作業（summary）は、子の作業の parent になり、辺を持たない。
"""
import json
import sys

import jpype
import mpxj  # noqa: F401  MPXJ の jar を JVM のクラスパスに置く

KINDS = {"FINISH_START": "FS", "START_START": "SS", "FINISH_FINISH": "FF", "START_FINISH": "SF"}


def days(duration, props, time_unit):
    return float(duration.convertUnits(time_unit.DAYS, props).getDuration()) if duration is not None else 0.0


def offset(moment, origin):
    """プロジェクトの開始からの日数。日付がなければ 0。"""
    return moment.toLocalDate().toEpochDay() - origin.toLocalDate().toEpochDay() if moment else 0


def parent_of(t):
    parent = t.getParentTask()
    return str(parent.getUniqueID()) if parent is not None and parent.getUniqueID().intValue() else ""


def task_row(t, props, origin, time_unit):
    d = days(t.getDuration(), props, time_unit)
    constraint = t.getConstraintType()
    return {"task": str(t.getUniqueID()), "title": str(t.getName() or ""), "d": [d, d, d],
            "budget": float(t.getCost() or 0), "account": str(t.getWBS() or ""), "parent": parent_of(t),
            "constraints": int(constraint is not None and str(constraint) != "AS_SOON_AS_POSSIBLE"),
            "summary": bool(t.getSummary()), "es": offset(t.getStart(), origin), "ef": offset(t.getFinish(), origin)}


def edge_rows(t, props, time_unit):
    return [{"pred": str(r.getPredecessorTask().getUniqueID()), "succ": str(t.getUniqueID()),
             "kind": KINDS.get(str(r.getType()), "FS"), "lag": days(r.getLag(), props, time_unit)}
            for r in t.getPredecessors()]


def read(path):
    from org.mpxj import TimeUnit
    from org.mpxj.reader import UniversalProjectReader

    project = UniversalProjectReader().read(path)
    props = project.getProjectProperties()
    origin = props.getStartDate()
    # 一意の ID が 0 の行は、プロジェクトそのものを表す要約の行である
    real = [t for t in project.getTasks() if t.getUniqueID() is not None and t.getUniqueID().intValue() != 0]
    return ([task_row(t, props, origin, TimeUnit) for t in real],
            [e for t in real for e in edge_rows(t, props, TimeUnit)])


def ends(tasks, edges):
    """(開始の作業, 終了の作業)。開始は、先行がなく最も早く始まる作業、終了は、後続がなく最も遅く終わる作業である。"""
    work = [t for t in tasks if not t["summary"]]
    preds, succs = {e["succ"] for e in edges}, {e["pred"] for e in edges}
    start = min((t for t in work if t["task"] not in preds), key=lambda t: t["es"], default=None)
    finish = max((t for t in work if t["task"] not in succs), key=lambda t: t["ef"], default=None)
    return start, finish


def main(path):
    jpype.startJVM()
    tasks, edges = read(path)
    start, finish = ends(tasks, edges)
    if start is None or finish is None:
        sys.exit("開始か終了の作業を決められない。")
    print(json.dumps({"type": "日程", "start": start["task"], "finish": finish["task"], "tasks": tasks, "edges": edges},
                     ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1])
