# 56 — TAR 归档与 GZIP 压缩校验

演示 Xu 标准库 `#archive/tar` 与 `#compress/gzip` 的内存级 `.tar.gz` 打包、PAX 扩展元数据、GZIP 头信息与无损解包校验：

- 使用 `#archive/tar` 写入目录、普通文件以及带 UTF-8 路径和自定义 PAX 扩展键值（`XULANG.module`）的条目
- 使用 `#compress/gzip`（Level 9）写入文件名与注释元数据，输出 RFC 1952 `.tar.gz` 字节流
- 解压并遍历归档条目，验证文件内容、PAX 记录与 SHA-256 摘要一致性

## 运行

```sh
make run EXAMPLE=56_archive_compress
```
