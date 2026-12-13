# 59 — XUM 零拷贝 MP4 / fMP4 容器封装、GOP 透视与流级 SHA-256

演示 `xum` 的零拷贝 ISOBMFF 容器引擎（`xum/format/mp4`、`xum/format/inspect`、`xum/format/hash`）：

- 基于 `#os/mmap` 将同一份 H.264 视频基本流同时零拷贝封装为：
  1. 带 Apple iTunes `ilst` 元数据标签与 Nero `chpl` 章节表的 **Faststart MP4**（`ftyp -> moov -> mdat`）
  2. 关键帧对齐的 **Fragmented MP4 (CMAF/fMP4)**（`ftyp -> moov(mvex) -> [moof + mdat]...`）
- 使用 `inspect.inspect_file` 毫秒级递归扫描 MP4 Box 树与 I/P/B GOP 帧序结构
- 使用 `hash.compare_media_hashes` 验证**容器无关流级 SHA-256**：即使 Faststart MP4 与 fMP4 文件字节完全不同（`file_identical == false`），其内部压缩媒体基本流摘要 100% 一致（`media_identical == true`）

## 运行

```sh
make run EXAMPLE=59_xum_mp4_container
```
