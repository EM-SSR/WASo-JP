"""画像、音声、動画の対象を、エディターとジャッジが確かめられる形にする。

エディターとジャッジは、画像を Read で開いて見る。音声と動画は Read で開けないので、ここで画像と測った値にする。
- 画像（PNG、JPEG など）：そのまま渡す。
- SVG と HTML：文字のまま渡し、Chromium で描画した画像も渡す。
- 音声：スペクトログラムと波形の画像、ラウドネスと true-peak の値、話し声の書き起こしを渡す。
- 動画：等間隔の場面の画像を渡す。音声の流れがあれば、音声と同じものも渡す。
作ったファイルは .work/media/{SHA-256 の先頭 16 字}/ に置き、同じファイルでは作り直さない。
"""
import hashlib
import os
import re
import shutil
import subprocess
from pathlib import Path

from society import REPO

IMAGE = {".png", ".jpg", ".jpeg", ".gif", ".webp"}
RENDER = {".svg", ".html", ".htm"}
AUDIO = {".wav", ".mp3", ".flac", ".ogg", ".m4a"}
VIDEO = {".mp4", ".webm", ".mov", ".mkv"}
OUT = REPO / ".work" / "media"
VIEWPORTS = {"desktop": (1280, 800), "mobile": (390, 844)}
FRAMES = 8
CHROME = Path(os.environ.get("LOCALAPPDATA", "")) / "ms-playwright"


def is_binary(path):
    """文字として読めない対象。強いルールの検査と、埋め込みの対象にしない。"""
    return Path(path).suffix.lower() in IMAGE | AUDIO | VIDEO


def is_media(path):
    return is_binary(path) or Path(path).suffix.lower() in RENDER


def _run(args):
    return subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600,
                          check=False)


def _chrome():
    found = sorted(CHROME.glob("chromium_headless_shell-*/chrome-headless-shell-win64/chrome-headless-shell.exe"))
    return found[-1] if found else None


def _render(file, out):
    exe = _chrome()
    if exe is None:
        return [], ["Chromium の headless shell が見つからないので、描画した画像はない。"]
    views = []
    for name, (w, h) in VIEWPORTS.items():
        png = out / f"render-{name}.png"
        if not png.exists():
            _run([str(exe), "--headless", "--disable-gpu", "--hide-scrollbars", f"--window-size={w},{h}",
                  f"--screenshot={png}", file.resolve().as_uri()])
        if png.exists():
            views.append((png, f"Chromium で描画した画像（{name}、{w}×{h}）"))
    return views, []


def _loudness(file):
    err = _run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(file), "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    summary = err[err.rfind("Summary:"):] if "Summary:" in err else ""
    values = {k: re.search(pat, summary) for k, pat in
              (("統合ラウドネス", r"I:\s*(-?[\d.]+) LUFS"), ("ラウドネスレンジ", r"LRA:\s*([\d.]+) LU"),
               ("true-peak", r"Peak:\s*(-?[\d.]+) dBFS"))}
    return [f"{k}：{m.group(1)}" for k, m in values.items() if m]


def _transcript(file):
    # ponytail: faster-whisper が入っているときだけ書き起こす。入れるのは、話し声を確かめる成果物が出たとき
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        return ["書き起こし：音声認識の部品（faster-whisper）が入っていないので、ない。"]
    segments, _ = WhisperModel("base").transcribe(str(file))
    text = "".join(s.text for s in segments).strip()
    return [f"書き起こし：{text or '（話し声はない）'}"]


def _audio(file, out):
    views = []
    for name, filt, caption in (("spectrogram", "showspectrumpic=s=1200x600:legend=1", "スペクトログラム（横は時間、縦は周波数）"),
                                ("waveform", "showwavespic=s=1200x300", "波形")):
        png = out / f"{name}.png"
        if not png.exists():
            _run(["ffmpeg", "-y", "-hide_banner", "-i", str(file), "-lavfi", filt, "-frames:v", "1", str(png)])
        if png.exists():
            views.append((png, caption))
    return views, _loudness(file) + _transcript(file)


def _duration(file):
    m = re.search(r"Duration:\s*(\d+):(\d+):([\d.]+)", _run(["ffmpeg", "-hide_banner", "-i", str(file)]).stderr)
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3)) if m else 0.0


def _video(file, out):
    seconds = _duration(file)
    if not list(out.glob("frame-*.png")) and seconds > 0:
        _run(["ffmpeg", "-y", "-hide_banner", "-i", str(file), "-vf", f"fps={FRAMES / seconds},scale=960:-1",
              "-frames:v", str(FRAMES), str(out / "frame-%02d.png")])
    frames = sorted(out.glob("frame-*.png"))
    views = [(f, f"場面 {i + 1}（{seconds * i / FRAMES:.1f} 秒ごろ）") for i, f in enumerate(frames)]
    notes = [f"長さ：{seconds:.1f} 秒"]
    if "Audio:" in _run(["ffmpeg", "-hide_banner", "-i", str(file)]).stderr:
        sound, values = _audio(file, out)
        views += sound
        notes += values
    return views, notes


def views(path):
    """(画像のパスと説明の列, 測った値の列) を返す。パスはリポジトリーのルートからの相対パスである。"""
    file = REPO / path
    suffix = file.suffix.lower()
    if suffix in IMAGE:
        return [(file, "画像")], []
    if shutil.which("ffmpeg") is None and suffix in AUDIO | VIDEO:
        return [], ["ffmpeg が見つからないので、音声と動画を画像にできない。"]
    out = OUT / hashlib.sha256(file.read_bytes()).hexdigest()[:16]
    out.mkdir(parents=True, exist_ok=True)
    make = {**dict.fromkeys(RENDER, _render), **dict.fromkeys(AUDIO, _audio), **dict.fromkeys(VIDEO, _video)}[suffix]
    return make(file, out)


def block(path):
    """エディターとジャッジのプロンプトに入れる文。画像を Read で開くように書く。"""
    shown, notes = views(path)
    lines = ["次の画像を Read で開いて、見て確かめる。"]
    lines += [f"- {p.relative_to(REPO).as_posix()}（{caption}）" for p, caption in shown]
    if notes:
        lines += ["", "測った値："] + [f"- {n}" for n in notes]
    return "\n".join(lines)


def readable(path):
    """対象の文字。画像、音声、動画では、見るファイルの一覧と測った値にする。SVG と HTML は、文字に描画した画像の一覧を足す。"""
    file = REPO / path
    if is_binary(path):
        return block(path)
    text = file.read_text(encoding="utf-8")
    return text + "\n\n" + block(path) if Path(path).suffix.lower() in RENDER else text
