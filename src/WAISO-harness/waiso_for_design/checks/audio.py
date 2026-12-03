"""loudness と true-peak（design/checks.md「loudness と true-peak」）。しきい値は EBU R 128 の h）と m）の値である。"""
import functools

from waiso_auth.checks import finding
from waiso_for_design import runner


@functools.lru_cache(maxsize=32)
def measure(path, mtime):
    """2 個の検査が同じ WAV を測るので、パスと更新の時刻で結果を使い回す。"""
    return runner.run("audio", path)


def _measured(file):
    data = measure(str(file), file.stat().st_mtime)
    if "lufs" not in data:
        return data, [dict(finding("audio", file, "チャンネルの配置を決められない", str(file), "channels"),
                           value=f"{data['channels']}、{data['mask']}", z="情報不足")]
    if data["seconds"] < 0.4:
        return data, [dict(finding("audio", file, "400 ms のブロックが 1 個もない", str(file), "too-short"),
                           value=f"{data['seconds']:.3f}", z="情報不足")]
    if data["lufs"] is None:
        return data, [dict(finding("audio", file, "全てのブロックがゲートで除かれた", str(file), "silent"), value="", z="情報不足")]
    return data, []


def loudness(file, params):
    data, missing = _measured(file)
    if missing:
        return missing
    target, tolerance = params.get("target", -23.0), params.get("tolerance", 1.0)
    if abs(data["lufs"] - target) > tolerance:
        return [dict(finding("loudness", file, f"ラウドネス {data['lufs']:.2f} LUFS が {target} ± {tolerance} の外にある",
                             str(file), "loudness"), value=f"{data['lufs']:.2f}")]
    return []


def true_peak(file, params):
    data, missing = _measured(file)
    if missing:
        return missing
    limit = params.get("max", -1.0)
    return [dict(finding("true-peak", file, f"true-peak {tp:.2f} dBTP が {limit} dBTP を超える", f"{file}:{i}", "true-peak"),
                 value=f"{tp:.2f}") for i, tp in enumerate(data["tp"]) if tp is not None and tp > limit]
