"""通知の音（sounds/notify.wav）を作る。

2 個の正弦波の音（880 Hz と 1,318.5 Hz）を、指数で減衰させて重ねる。統合したラウドネスが −23.0 LUFS（Loudness Units relative to Full Scale）になるように、
pyebur128 で測った値から増幅率を決める。WAV（Waveform Audio File Format）の形式は、次のとおりである。

- 標本化の周波数：48 kHz
- チャンネル：1 個
- 量子化：16 ビットのリニア PCM（Pulse Code Modulation）

実行の仕方は、scripts/README.md にある。
"""
from pathlib import Path

import numpy as np
from pyebur128 import ChannelType, MeasurementMode, R128State, get_loudness_global, get_true_peak
import soundfile

RATE = 48000
SECONDS = 1.2
TARGET_LUFS = -23.0
OUT = Path(__file__).resolve().parent.parent / "sounds" / "notify.wav"


def decaying_sine(frequency, start, decay):
    """start 秒から鳴り始め、時定数 decay 秒で減衰する正弦波。

    音の立ち上がりの時間は 5 ms である。立ち上がりをなだらかにすると、音の始まりの雑音が出ない。
    """
    time = np.arange(int(RATE * SECONDS)) / RATE - start
    rise = np.clip(time / 0.005, 0, 1)
    envelope = np.where(time >= 0, np.exp(-np.clip(time, 0, None) / decay) * rise, 0.0)
    return envelope * np.sin(2 * np.pi * frequency * time)


def measure(samples):
    """統合したラウドネス（単位は LUFS）と、true-peak のレベル（単位は decibels True Peak、dBTP）。"""
    meter = R128State(1, RATE, MeasurementMode.MODE_I | MeasurementMode.MODE_TRUE_PEAK)
    meter.set_channel(0, ChannelType.LEFT)
    meter.add_frames(np.ascontiguousarray(samples, dtype=np.float64), len(samples))
    return get_loudness_global(meter), 20 * np.log10(get_true_peak(meter, 0))


def main():
    wave = decaying_sine(880.0, 0.0, 0.18) + decaying_sine(1318.5, 0.2, 0.35)
    fade = np.clip((SECONDS - np.arange(len(wave)) / RATE) / 0.05, 0, 1)
    wave = wave * fade / np.max(np.abs(wave))
    for _ in range(3):
        integrated, _ = measure(wave)
        wave = wave * 10 ** ((TARGET_LUFS - integrated) / 20)
    soundfile.write(OUT, wave, RATE, subtype="PCM_16")
    integrated, true_peak = measure(soundfile.read(OUT)[0])
    print(f"{OUT.name}: {integrated:.2f} LUFS, true-peak {true_peak:.2f} dBTP")


if __name__ == "__main__":
    main()
