# 58 — XUM 广播级音频 DSP 与节拍检测

演示 `xum` 多媒体引擎的纯 Xu 广播级音频处理能力（零外部动态库依赖）：

- `xum/format/wav`：合成带 120 BPM 鼓点瞬态、440 Hz/660 Hz 双声道和弦及静音间歇的 48 kHz 立体声 WAV 文件并回读校验
- `xum/dsp/loudness`：ITU-R BS.1770-4 / EBU R128 K 加权综合响度（LUFS）、4 倍过采样真峰值（dBTP）计量、`-14.0 LUFS` 软拐点归一化与 RMS 静音区间检测
- `xum/dsp/beats`：多频段瞬态包络 + 自相关梳状滤波 BPM 速度估计与 4/4 拍小节强拍（Downbeat）网格对齐

## 运行

```sh
make run EXAMPLE=58_xum_audio_dsp
```
