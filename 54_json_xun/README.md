# 54 — JSON 与 XUN 结构化文档处理

演示 Xu 标准库 `#encoding/xun` 与 `#encoding/json` 的完整文档构建、零拷贝单 Arena 解析、强类型提取与双向格式转换：

- 构建带类型标签（`!i`、`!f`、`!b`、`!ver`）的 XUN 配置树并编码为规范化文本
- 解析 XUN 文档并将服务配置与路由规则无损转换为格式化 JSON
- 使用 `#encoding/json` 解析、紧凑化（`compact`）与缩进美化（`indent`）

## 运行

```sh
make run EXAMPLE=54_json_xun
```
