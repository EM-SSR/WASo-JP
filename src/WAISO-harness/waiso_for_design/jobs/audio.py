"""soundfile と pyebur128 で、WAV の統合したラウドネス L_KG と、チャンネルごとの true-peak を計算する。

waiso_for_design/runner.py が、2 個のライブラリーを入れた uv の環境で走らせる。waiso のパッケージを読み込まない。
引数は WAV のパス、出力は標準出力の JSON である。チャンネルの配置を決められないときは、channels の値だけを返す。
"""
import json
import math
import sys

import numpy
import soundfile
from pyebur128 import (
    ChannelType,
    MeasurementMode,
    R128State,
    get_loudness_global,
    get_true_peak,
)

# checks.md「loudness と true-peak」の表。6 チャンネルは、WAVE_FORMAT_EXTENSIBLE のチャンネルマスクが 0x3F のときに限る
LAYOUTS = {1: [ChannelType.LEFT], 2: [ChannelType.LEFT, ChannelType.RIGHT],
           6: [ChannelType.LEFT, ChannelType.RIGHT, ChannelType.CENTER, ChannelType.UNUSED,
               ChannelType.LEFT_SURROUND, ChannelType.RIGHT_SURROUND]}


def channel_mask(path):
    """WAVE_FORMAT_EXTENSIBLE の fmt のチャンネルマスク。拡張の形式でなければ None。"""
    with open(path, "rb") as f:
        data = f.read(4096)
    at = data.find(b"fmt ")
    if at < 0 or int.from_bytes(data[at + 8:at + 10], "little") != 0xFFFE:
        return None
    return int.from_bytes(data[at + 28:at + 32], "little")


def main(path):
    samples, rate = soundfile.read(path, dtype="float64", always_2d=True)
    n, mask = samples.shape[1], channel_mask(path)
    out = {"channels": n, "mask": mask, "seconds": len(samples) / rate}
    if n not in LAYOUTS or (n == 6 and mask != 0x3F):
        json.dump(out, sys.stdout)
        return
    state = R128State(n, rate, MeasurementMode.MODE_I | MeasurementMode.MODE_TRUE_PEAK)
    for i, kind in enumerate(LAYOUTS[n]):
        state.set_channel(i, kind)
    # add_frames は、チャンネルを交互に並べた 1 次元の連続した配列を受け取る
    state.add_frames(numpy.ascontiguousarray(samples).ravel(), len(samples))
    loudness = get_loudness_global(state)
    out["lufs"] = None if math.isinf(loudness) else loudness
    peaks = [get_true_peak(state, i) for i in range(n)]
    out["tp"] = [20 * math.log10(p) if p > 0 else None for p in peaks]
    json.dump(out, sys.stdout)


if __name__ == "__main__":
    main(sys.argv[1])
