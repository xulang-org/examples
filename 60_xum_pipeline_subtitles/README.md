# 60 — XUM 声明式 `.xun` 媒体管线编译与字幕引擎

演示 `xum` 的声明式媒体图编译器（`xum/graph/dsl` + `xum/graph/compiler`）与多格式字幕转换引擎（`xum/format/subtitle`）：

- 解析结构化 `.xun` 媒体转码与特效管线（替代晦涩的 FFmpeg `-filter_complex` 字符串）
- 自动推导 4K 10-bit HDR10 (`BT.2020 / SMPTE ST 2084 PQ`) 到 1080p SDR (`BT.709`) 的 ITU-R BT.2390 色调映射与色域转换，将缩放、调色、CAS 锐化、暗角、时间码 HUD 与字幕烧录融合编译为**单次 Dispatch 的 Metal Compute Shader (`msl_source`)**
- 解析带 HTML 样式标签的 SRT 字幕，无损转换为 WebVTT 与 1080p ASS/SSA 字幕脚本

## 运行

```sh
make run EXAMPLE=60_xum_pipeline_subtitles
```
