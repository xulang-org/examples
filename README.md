# Xu 示例

<p align="center"><img src="brand/xu_classic.svg" alt="Xu" width="72" height="72"></p>

[English](README.en.md) · [简体中文](README.md)

语言教程、可运行示例与桌面 / 移动端 / 多媒体引擎（`xum`）/ 游戏引擎（`nexus`）/ 操作系统（`xuos`）/ 嵌入式 / 裸机示例的独立仓库。

默认与语言仓库 `xu`、`packages`、`xum`、`nexus`、`xuos` 放在同级目录，使用当前产品编译器；贡献规则见
[CONTRIBUTING.md](CONTRIBUTING.md)。

```sh
make run EXAMPLE=01_hello
make check EXAMPLE=17_database_postgres
make stdlib-ext # 编译并运行 JSON/XUN、现代密码学、TAR+GZIP 与 SIMD/Tensor 示例
make xum        # 编译并运行 XUM 广播级音频 DSP、零拷贝 MP4/fMP4 与管线编译示例
make nexus      # 编译并运行 Nexus 并行 ECS、3D 寻路/ORCA/行为树、CSG 建模与物理混音示例
make xuos       # 编译并校验 XuOS .xex 应用 (x64/rv32)、Darwin/XNU 与 XuCore 能力微内核示例
make wasm       # 编译并验证 WASM 的加法、循环、递归（需要 Node.js）
XU_ROOT=/path/to/xu make run EXAMPLE=01_hello
```

`XU_ROOT` 选择语言仓库；`XU` 可显式选择 hosted 产品编译器。
驱动、`xum` 与 `nexus` 示例的清单分别通过 `file:../../packages`、`file:../../xum`、`file:../../nexus` 引用同级根模块；
若改变目录布局，应相应调整这些显式依赖路径。
SQLite 示例须先准备 packages 的原生桥；完整步骤与当前 macOS 目标限制见
[SQLite 示例](22_standalone_sqlite/README.md)。Native C 的归档准备见
[Native C 示例](19_native_c/README.md)。
输出放在忽略的 `build/`，不提交编译器或运行产物。

- [UI 示例：绘图、编辑控件、菜单、屏幕查询、多窗口与 WebView 请求](16_ui_webview/)
- [XACP：启动发现、stdio 控制与本机 TCP 会话](xacp/README.md)
- [语言使用帮助](USAGE.md)
- [语言特色](FEATURES.md)

UI 打包器和 HTTP 部署工具仍属于语言产品工具，可从 `$XU_ROOT/scripts/`
调用，并用 `XU_EXAMPLES_ROOT` 或显式 `--src` / `--source` 选择本仓库内容。

```sh
make ui-list
make ui-check UI=all
make ui-run UI=workbench
```

## 构建入口

通用入口支持下表中的普通 Xu 程序；UI、原生库、WASM 与交叉编译的 XuOS 目标见各组说明。网络与数据库示例运行前须按各自 README 和 `main.xu` 准备服务、连接配置与测试数据。编译通常不连接这些服务。

SQLite 示例须先准备原生桥，当前一步链接流程仅支持 macOS，详见 [22_standalone_sqlite](22_standalone_sqlite/README.md) 和 [36_test_sqlite_pool](36_test_sqlite_pool/README.md)；[28_test_pools](28_test_pools/README.md) 同样导入 SQLite，也需要该准备步骤。

## 基础语言

01–10 对应 [`USAGE.md`](USAGE.md) 的语言教程与 [`FEATURES.md`](FEATURES.md) 的特色表：

| 目录 | 内容与运行提示 |
|---|---|
| [01_hello](01_hello/README.md) | 程序骨架与输出（§1） |
| [02_bindings](02_bindings/README.md) | 绑定与常量（§2） |
| [03_control_flow](03_control_flow/README.md) | 控制流（§4） |
| [04_functions_methods](04_functions_methods/README.md) | 函数、结构体与方法（§5） |
| [05_errors](05_errors/README.md) | 错误处理（§6） |
| [06_ownership_borrow](06_ownership_borrow/README.md) | 所有权与借用（§7） |
| [07_arrays_strings](07_arrays_strings/README.md) | 数组与字符串（§8） |
| [08_enum_match](08_enum_match/README.md) | Enum 与 match（§9） |
| [09_generics_temp](09_generics_temp/README.md) | 泛型、`struct@` 与 `any`（§10） |
| [10_concurrency](10_concurrency/README.md) | 协程与信道（§11） |

## HTTP、TCP 与 UDP

| 目录 | 内容与运行提示 |
|---|---|
| [11_http_server](11_http_server/README.md) | HTTP 路由 |
| [12_file_server](12_file_server/README.md) | HTTP 文件服务 |
| [13_http_context](13_http_context/README.md) | HTTP Context 与 mux |
| [14_tcp_echo](14_tcp_echo/README.md) | TCP echo |
| [15_udp_echo](15_udp_echo/README.md) | UDP echo |

## 标准库进阶：编码、密码学、归档与 SIMD / Tensor

| 目录 | 内容与运行提示 |
|---|---|
| [54_json_xun](54_json_xun/README.md) | `#encoding/xun` 与 `#encoding/json` 文档树构造、强类型解析、格式化与双向互转 |
| [55_crypto_security](55_crypto_security/README.md) | `#crypto/ed25519` 签名验签、`XChaCha20-Poly1305` AEAD 认证加密与 `#crypto/hmac` 校验 |
| [56_archive_compress](56_archive_compress/README.md) | `#archive/tar`（PAX UTF-8 扩展头）打包与 `#compress/gzip` 压缩解压及 SHA-256 校验 |
| [57_simd_tensor](57_simd_tensor/README.md) | 128-bit `#simd` 向量核（FMA/SAD/PSNR）与 `#tensor` 大模型算子（RMSNorm/RoPE/SDPA/SwiGLU/Q8_0/LoRA/AdamW） |

## XUM 多媒体与广播级 DSP 引擎

| 目录 | 内容与运行提示 |
|---|---|
| [58_xum_audio_dsp](58_xum_audio_dsp/README.md) | 纯 Xu WAV 合成、ITU-R BS.1770-4 / EBU R128 响度计量与 `-14 LUFS` 归一化、静音区间检测及 BPM 节拍追踪 |
| [59_xum_mp4_container](59_xum_mp4_container/README.md) | `#os/mmap` 零拷贝 Faststart MP4 与 CMAF/fMP4 封装、Box/GOP 帧序透视与容器无关流级 SHA-256 一致性校验 |
| [60_xum_pipeline_subtitles](60_xum_pipeline_subtitles/README.md) | `.xun` 媒体管线 DSL 解析、4K HDR10 → 1080p SDR 单通道融合 Metal Compute Shader 编译与 SRT/WebVTT/ASS 字幕互转 |

## Nexus 2D / 3D 游戏引擎

| 目录 | 内容与运行提示 |
|---|---|
| [61_nexus_ecs_parallel](61_nexus_ecs_parallel/README.md) | Archetype SoA ECS 列式存储、无冲突并行波次调度器编译与 4 协程 `EcsWorkerPool` 批量实体仿真 |
| [62_nexus_nav_ai](62_nexus_nav_ai/README.md) | 3D 坡度过滤 NavMesh 构建、A* + 3D Funnel 寻路、ORCA/RVO `CrowdSolver3D` 双向避障与响应式战术行为树 AI |
| [63_nexus_csg_modeling](63_nexus_csg_modeling/README.md) | 程序化 3D BSP CSG 布尔白盒建模、T-junction 缝合、MikkTSpace 切线编译及 Binary STL / GLB 2.0 资产导出 |
| [64_nexus_physics_audio](64_nexus_physics_audio/README.md) | 3D 连续碰撞 `move_and_slide` + 穿透射线检测，联动 32 声道 DSP 混音器（Biquad/Delay/Reverb/Lookahead Limiter）离线渲染 |

## XuOS 混合能力微内核与嵌入式操作系统

| 目录 | 内容与运行提示 |
|---|---|
| [65_xuos_xex_inspector](65_xuos_xex_inspector/README.md) | 宿主机可运行的 XuOS `.xex` 原生可执行镜像构建/W^X/逐页 SHA-256 校验器、能力句柄单调权限衰减与 XUNP v1 CRC-16 协议验证 |
| [66_xuos_hosted_app](66_xuos_hosted_app/README.md) | 原生 XuOS 64 位 `.xex` 托管应用（`--target xuos-x64`）：VMO 0-syscall 视图、O(1) CoW 分裂、跨协程 XuChannel 能力传递与无锁 `XUSHMRNG` 环 |
| [67_xuos_darwin_mach](67_xuos_darwin_mach/README.md) | Freestanding Ring 3 Darwin/XNU 混合人格用户态程序（`x64-none`）：64-bit CommPage 0-syscall 时钟、Mach OOL CoW、`kqueue`/`kevent64` 与 Seatbelt 沙箱 |
| [68_xuos_xucore_cap](68_xuos_xucore_cap/README.md) | Freestanding Ring 3 XuCore 原生能力微内核用户态程序（`x64-none`）：`XU_SYS_*`（`0x03000000+`）VMO、`HANDLE_DUP`、`XuChannel`、`WaitSet` 与 `XuRing` |
| [69_xuos_embedded_rv32](69_xuos_embedded_rv32/README.md) | 32 位嵌入式 RISC-V（ESP32-P4 / RV32 PMP/MPU）XuOS 原生 `.xex` 应用（`--target xuos-rv32 --allow-int64-pairs`）构建与镜像检验 |

## XACP 控制协议

| 目录 | 内容与运行提示 |
|---|---|
| [xacp](xacp/README.md) | 启动发现、安全启动、stdio 控制及本机 TCP 会话；完整规范见 [PROTOCOL.md](xacp/PROTOCOL.md)。 |

## 裸机与内核开发

| 目录 | 内容与运行提示 |
|---|---|
| [baremetal/kernel_poc](baremetal/kernel_poc/README.md) | Freestanding 内核开发示例（`x64-none` / `arm64-none` / `riscv64-none`、MMU/IRQ、VirtIO、UEFI 与系统调用）。 |

## 嵌入式与 ESP32

| 目录 | 内容与运行提示 |
|---|---|
| [esp32](esp32/README.md) | ESP32 / ESP32-C3 裸机与 ESP-IDF 固件示例（`idf_cyd`、`xu_flipper`、`status_demo`、`mqtt_agent`）。 |
| [53_esp32_ui](53_esp32_ui/README.md) | ESP32 图形界面与触控交互示例。 |

## 本地 LLM 推理

> 本地大模型推理与服务引擎 `llm_engine` 已独立为 [`github.com/xulang-org/xllm`](https://github.com/xulang-org/xllm) 仓库。

## 移动端 Phone 应用

| 目录 | 内容与运行提示 |
|---|---|
| [phone_counter](phone_counter/README.md) | 最小 iOS / Android Phone 计数器与旋转状态保留示例。 |
| [phone_gallery](phone_gallery/README.md) | 基于 `#ui/phone` 的多页面移动端设计画廊示例。 |
| [phone_game](phone_game/main.xu) | 基于 `#app` 的原生 ARM64 GPU Phone 游戏呈现示例。 |

## UI 与设计系统

| 目录 | 内容与运行提示 |
|---|---|
| [16_ui_webview](16_ui_webview/README.md) | 原生 UI、绘图、控件与 WebView。使用 `python3 scripts/ui_examples.py list` 查看统一入口；设计系统 HTTP 服务和未注册应用按各自 README 构建。 |
| [xu_design_system](16_ui_webview/xu_design_system/README.md) | 设计系统的独立 HTTP 入口。 |
| [zicq_ui](zicq_ui/README.md) | 聊天界面示例。 |

## 原生互操作

| 目录 | 内容与运行提示 |
|---|---|
| [19_native_c](19_native_c/README.md) | C → XUNATIVE 归档 → Xu 静态链接。先生成 `native/native_add.xulib`，再使用通用构建入口。 |
| [20_c_export_lib](20_c_export_lib/README.md) | Xu 导出静态库、动态库与多语言调用。使用目录内的 Makefile 或 `build_and_test.sh`，工具链要求见 README。 |

## 数据库与独立驱动

| 目录 | 内容与运行提示 |
|---|---|
| [17_database_postgres](17_database_postgres/README.md) | database/sql 与 PostgreSQL |
| [18_database_mysql](18_database_mysql/README.md) | database/sql 与 MySQL/MariaDB |
| [21_standalone_redis](21_standalone_redis/README.md) | 独立 Redis 驱动的命令编码、键值操作、流水线与连接池 |
| [22_standalone_sqlite](22_standalone_sqlite/README.md) | 独立 SQLite 驱动的本地数据库、参数化查询与事务操作 |
| [23_standalone_memcached](23_standalone_memcached/README.md) | 独立 Memcached 客户端的缓存读写与计数操作 |
| [24_standalone_nats](24_standalone_nats/README.md) | 独立 NATS 客户端的发布订阅与消息收发 |
| [25_standalone_mqtt](25_standalone_mqtt/README.md) | 独立 MQTT 客户端的主题订阅与消息发布 |
| [26_standalone_elasticsearch](26_standalone_elasticsearch/README.md) | 独立 Elasticsearch 客户端的索引、文档操作与连接池 |
| [27_standalone_s3](27_standalone_s3/README.md) | 独立 S3 客户端的签名计算、对象存储访问与连接池 |
| [28_test_pools](28_test_pools/README.md) | 集中演示 Redis、Memcached、NATS、MQTT、Elasticsearch、S3、SQLite 和 PostgreSQL 的连接池 |
| [29_standalone_clickhouse](29_standalone_clickhouse/README.md) | 独立 ClickHouse 客户端的查询与连接池 |
| [30_standalone_etcd](30_standalone_etcd/README.md) | 独立 etcd 客户端的键值操作、租约与连接池 |
| [31_standalone_mongodb](31_standalone_mongodb/README.md) | 独立 MongoDB 客户端的握手、文档操作与连接池 |
| [32_standalone_influxdb](32_standalone_influxdb/README.md) | 独立 InfluxDB 客户端的健康检查、数据写入、查询与连接池 |
| [33_standalone_kafka](33_standalone_kafka/README.md) | 独立 Kafka 客户端的连接检查、消息生产、拉取与连接池 |
| [34_standalone_postgres](34_standalone_postgres/README.md) | 独立 PostgreSQL 驱动的数据库访问与连接池 |
| [35_standalone_mysql](35_standalone_mysql/README.md) | 独立 MySQL 驱动的数据库访问与连接池 |
| [36_test_sqlite_pool](36_test_sqlite_pool/README.md) | SQLite 连接池的复用与数据库操作 |
| [37_standalone_rabbitmq](37_standalone_rabbitmq/README.md) | 独立 RabbitMQ 客户端的消息操作与连接池 |
| [38_standalone_qdrant](38_standalone_qdrant/README.md) | 独立 Qdrant 客户端的向量数据库访问与连接池 |
| [39_standalone_consul](39_standalone_consul/README.md) | 独立 Consul 客户端的服务访问与连接池 |
| [40_standalone_prometheus](40_standalone_prometheus/README.md) | Prometheus 指标文本生成与 Pushgateway 连接池 |
| [41_standalone_neo4j](41_standalone_neo4j/README.md) | 独立 Neo4j 客户端的 Cypher 数据操作与连接池 |
| [42_standalone_cassandra](42_standalone_cassandra/README.md) | 独立 Cassandra 客户端的 CQL 数据操作与连接池 |
| [43_standalone_nacos](43_standalone_nacos/README.md) | 独立 Nacos 客户端的服务注册、配置访问与连接池 |
| [44_standalone_chroma](44_standalone_chroma/README.md) | 独立 Chroma 客户端的集合、数据操作与连接池 |
| [45_standalone_zookeeper](45_standalone_zookeeper/README.md) | 独立 ZooKeeper 客户端的四字命令与连接池 |
| [46_standalone_grpc](46_standalone_grpc/README.md) | Protobuf 字段编码、gRPC 一元调用与连接池 |
| [47_standalone_websocket](47_standalone_websocket/README.md) | WebSocket 握手、帧掩码、回显与协程连接池 |
| [48_standalone_smtp](48_standalone_smtp/README.md) | 独立 SMTP 客户端的邮件事务与连接池 |
| [49_standalone_dns](49_standalone_dns/README.md) | DNS 报文编码、应答解析与 TCP DNS 连接池 |
| [50_standalone_milvus](50_standalone_milvus/README.md) | 独立 Milvus 客户端的集合配置、向量实体与连接池 |
| [51_standalone_meilisearch](51_standalone_meilisearch/README.md) | 独立 Meilisearch 客户端的健康检查、索引、文档写入与连接池 |

## WebAssembly

| 目录 | 内容与运行提示 |
|---|---|
| [52_wasm](52_wasm/README.md) | Xu → WASM 的整数计算与 frame ABI。使用 `make wasm`（需要 Node.js）；浏览器预览步骤见 README。 |

交叉编译普通语言示例时，可在仓库根执行（`xu` 已加入 `PATH`）：

```sh
mkdir -p build
xu build 01_hello/main.xu --target linux-x64 -o build/hello_linux_x64
```

## 许可证

本仓库采用 [Xu Commercial License 1.0](LICENSE) 商业授权协议（个人学习、非商业与评估用途免费；任何商业、企业、生产环境使用及 AI/ML 训练与数据挖掘均需获取书面商业授权，详见 [xulang.org](https://xulang.org)）。
