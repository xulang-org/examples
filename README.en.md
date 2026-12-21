# Xu Examples

<p align="center"><img src="brand/xu_classic.svg" alt="Xu" width="72" height="72"></p>

[English](README.en.md) · [简体中文](README.md)

Standalone repository of language tutorials, runnable examples, and desktop / mobile / multimedia engine (`xum`) / game engine (`nexus`) / operating system (`xuos`) / embedded / bare-metal examples.

By default, this repository sits alongside the language repository `xu`, `packages`, `xum`, `nexus`, and `xuos` as sibling directories and uses the current product compiler; see [CONTRIBUTING.md](CONTRIBUTING.md) for contribution rules.

```sh
make run EXAMPLE=01_hello
make check EXAMPLE=17_database_postgres
make stdlib-ext # Compile and run JSON/XUN, modern crypto, TAR+GZIP, and SIMD/Tensor examples
make xum        # Compile and run XUM broadcast audio DSP, zero-copy MP4/fMP4, and pipeline compilation examples
make nexus      # Compile and run Nexus parallel ECS, 3D pathfinding/ORCA/behavior trees, CSG modeling, and physics-audio mixing examples
make xuos       # Compile and verify XuOS .xex apps (x64/rv32), Darwin/XNU, and XuCore capability microkernel examples
make wasm       # Compile and verify WASM addition, loops, and recursion (requires Node.js)
XU_ROOT=/path/to/xu make run EXAMPLE=01_hello
```

`XU_ROOT` selects the compiler repository; `XU` explicitly selects the hosted product compiler.
Manifests for driver, `xum`, and `nexus` examples reference sibling root modules via `file:../../packages`, `file:../../xum`, and `file:../../nexus` respectively;
adjust these explicit dependency paths accordingly if you change the directory layout.
SQLite examples require preparing the native bridge in `packages` first; see [SQLite example](22_standalone_sqlite/README.md) for full instructions and current macOS target restrictions. For Native C archive preparation, see [Native C example](19_native_c/README.md).
Outputs are written to the git-ignored `build/` directory; neither compiler nor runtime artifacts are committed.

- [UI examples: drawing, edit controls, menus, screen queries, multi-window, and WebView requests](16_ui_webview/)
- [XACP: launch discovery, stdio control, and local TCP sessions](xacp/README.md)
- [Language Usage Guide](USAGE.md)
- [Language Features](FEATURES.md)

The UI packager and HTTP deploy tools remain part of the language product tools and can be invoked from `$XU_ROOT/scripts/`, selecting examples from this repository via `XU_EXAMPLES_ROOT` or explicit `--src` / `--source`.

```sh
make ui-list
make ui-check UI=all
make ui-run UI=workbench
```

## Build Entry Points

The generic entry points support ordinary Xu programs in the tables below; see each group's notes for UI, native libraries, WASM, and cross-compiled XuOS targets. Before running network and database examples, prepare services, connection configuration, and test data according to each example's README and `main.xu`. Compilation alone normally does not connect to those services.

SQLite examples require preparing the native bridge first; the current single-step link flow supports macOS only — see [22_standalone_sqlite](22_standalone_sqlite/README.md) and [36_test_sqlite_pool](36_test_sqlite_pool/README.md); [28_test_pools](28_test_pools/README.md) also imports SQLite and requires this setup step.

## Core Language

01–10 correspond to the language tutorial in [`USAGE.md`](USAGE.md) and the feature table in [`FEATURES.md`](FEATURES.md):

| Directory | Contents & Run Notes |
|---|---|
| [01_hello](01_hello/README.md) | Program skeleton and output (§1) |
| [02_bindings](02_bindings/README.md) | Bindings and constants (§2) |
| [03_control_flow](03_control_flow/README.md) | Control flow (§4) |
| [04_functions_methods](04_functions_methods/README.md) | Functions, structs, and methods (§5) |
| [05_errors](05_errors/README.md) | Error handling (§6) |
| [06_ownership_borrow](06_ownership_borrow/README.md) | Ownership and borrowing (§7) |
| [07_arrays_strings](07_arrays_strings/README.md) | Arrays and strings (§8) |
| [08_enum_match](08_enum_match/README.md) | Enums and `match` (§9) |
| [09_generics_temp](09_generics_temp/README.md) | Generics, `struct@`, and `any` (§10) |
| [10_concurrency](10_concurrency/README.md) | Coroutines and channels (§11) |

## HTTP, TCP, and UDP

| Directory | Contents & Run Notes |
|---|---|
| [11_http_server](11_http_server/README.md) | HTTP routing |
| [12_file_server](12_file_server/README.md) | HTTP file serving |
| [13_http_context](13_http_context/README.md) | HTTP Context and mux |
| [14_tcp_echo](14_tcp_echo/README.md) | TCP echo |
| [15_udp_echo](15_udp_echo/README.md) | UDP echo |

## Extended Standard Library: Encoding, Cryptography, Archives, and SIMD / Tensor

| Directory | Contents & Run Notes |
|---|---|
| [54_json_xun](54_json_xun/README.md) | `#encoding/xun` and `#encoding/json` document tree construction, strongly typed parsing, formatting, and bidirectional conversion |
| [55_crypto_security](55_crypto_security/README.md) | `#crypto/ed25519` signing/verification, `XChaCha20-Poly1305` AEAD authenticated encryption, and `#crypto/hmac` verification |
| [56_archive_compress](56_archive_compress/README.md) | `#archive/tar` (PAX UTF-8 extended headers) archiving, `#compress/gzip` compression/decompression, and SHA-256 verification |
| [57_simd_tensor](57_simd_tensor/README.md) | 128-bit `#simd` vector kernels (FMA/SAD/PSNR) and `#tensor` LLM operators (RMSNorm/RoPE/SDPA/SwiGLU/Q8_0/LoRA/AdamW) |

## XUM Multimedia & Broadcast-Grade DSP Engine

| Directory | Contents & Run Notes |
|---|---|
| [58_xum_audio_dsp](58_xum_audio_dsp/README.md) | Pure-Xu WAV synthesis, ITU-R BS.1770-4 / EBU R128 loudness metering and `-14 LUFS` normalization, silence interval detection, and BPM beat tracking |
| [59_xum_mp4_container](59_xum_mp4_container/README.md) | `#os/mmap` zero-copy Faststart MP4 and CMAF/fMP4 muxing, Box/GOP frame-order inspection, and container-agnostic stream-level SHA-256 consistency verification |
| [60_xum_pipeline_subtitles](60_xum_pipeline_subtitles/README.md) | `.xun` media pipeline DSL parsing, 4K HDR10 → 1080p SDR single-pass fused Metal Compute Shader compilation, and SRT/WebVTT/ASS subtitle conversion |

## Nexus 2D / 3D Game Engine

| Directory | Contents & Run Notes |
|---|---|
| [61_nexus_ecs_parallel](61_nexus_ecs_parallel/README.md) | Archetype SoA ECS columnar storage, conflict-free parallel wave scheduler compilation, and 4-coroutine `EcsWorkerPool` batch entity simulation |
| [62_nexus_nav_ai](62_nexus_nav_ai/README.md) | 3D slope-filtered NavMesh generation, A* + 3D Funnel pathfinding, ORCA/RVO `CrowdSolver3D` reciprocal collision avoidance, and reactive tactical behavior-tree AI |
| [63_nexus_csg_modeling](63_nexus_csg_modeling/README.md) | Procedural 3D BSP CSG boolean white-box modeling, T-junction stitching, MikkTSpace tangent compilation, and Binary STL / GLB 2.0 asset export |
| [64_nexus_physics_audio](64_nexus_physics_audio/README.md) | 3D continuous collision `move_and_slide` + penetration raycasting, coupled with a 32-channel DSP mixer (Biquad/Delay/Reverb/Lookahead Limiter) offline render |

## XuOS Hybrid Capability Microkernel & Embedded OS

| Directory | Contents & Run Notes |
|---|---|
| [65_xuos_xex_inspector](65_xuos_xex_inspector/README.md) | Host-runnable XuOS `.xex` native executable image builder, W^X / per-page SHA-256 verifier, monotonic capability-handle permission attenuation, and XUNP v1 CRC-16 protocol verification |
| [66_xuos_hosted_app](66_xuos_hosted_app/README.md) | Native XuOS 64-bit `.xex` hosted application (`--target xuos-x64`): VMO 0-syscall views, O(1) CoW splitting, cross-coroutine XuChannel capability transfer, and lock-free `XUSHMRNG` rings |
| [67_xuos_darwin_mach](67_xuos_darwin_mach/README.md) | Freestanding Ring 3 Darwin/XNU hybrid-personality userspace program (`x64-none`): 64-bit CommPage 0-syscall clock, Mach OOL CoW, `kqueue`/`kevent64`, and Seatbelt sandbox |
| [68_xuos_xucore_cap](68_xuos_xucore_cap/README.md) | Freestanding Ring 3 XuCore native capability microkernel userspace program (`x64-none`): `XU_SYS_*` (`0x03000000+`) VMOs, `HANDLE_DUP`, `XuChannel`, `WaitSet`, and `XuRing` |
| [69_xuos_embedded_rv32](69_xuos_embedded_rv32/README.md) | 32-bit embedded RISC-V (ESP32-P4 / RV32 PMP/MPU) XuOS native `.xex` app (`--target xuos-rv32 --allow-int64-pairs`) build and image verification |

## XACP Control Protocol

| Directory | Contents & Run Notes |
|---|---|
| [xacp](xacp/README.md) | Launch discovery, secure launch, stdio control, and local TCP sessions; see [PROTOCOL.md](xacp/PROTOCOL.md) for the full specification. |

## Bare-Metal & Kernel Development

| Directory | Contents & Run Notes |
|---|---|
| [baremetal/kernel_poc](baremetal/kernel_poc/README.md) | Freestanding kernel development examples (`x64-none` / `arm64-none` / `riscv64-none`, MMU/IRQ, VirtIO, UEFI, and syscalls). |

## Embedded & ESP32

| Directory | Contents & Run Notes |
|---|---|
| [esp32](esp32/README.md) | ESP32 / ESP32-C3 bare-metal and ESP-IDF firmware examples (`idf_cyd`, `xu_flipper`, `status_demo`, `mqtt_agent`). |
| [53_esp32_ui](53_esp32_ui/README.md) | ESP32 graphical UI and touch-interaction example. |

## Local LLM Inference

> The `llm_engine` local LLM inference and serving engine has moved to its own standalone repository: [`github.com/xulang-org/xllm`](https://github.com/xulang-org/xllm).

## Mobile Phone Apps

| Directory | Contents & Run Notes |
|---|---|
| [phone_counter](phone_counter/README.md) | Minimal iOS / Android Phone counter with rotation state preservation. |
| [phone_gallery](phone_gallery/README.md) | Multi-page mobile design gallery example built on `#ui/phone`. |
| [phone_game](phone_game/main.xu) | Native ARM64 GPU Phone game rendering example built on `#app`. |

## UI & Design System

| Directory | Contents & Run Notes |
|---|---|
| [16_ui_webview](16_ui_webview/README.md) | Native UI, drawing, widgets, and WebView. Run `python3 scripts/ui_examples.py list` for unified entry points; build the design system HTTP server and unregistered apps per their respective READMEs. |
| [xu_design_system](16_ui_webview/xu_design_system/README.md) | Standalone HTTP entry point for the design system. |
| [zicq_ui](zicq_ui/README.md) | Chat UI example. |

## Native Interop

| Directory | Contents & Run Notes |
|---|---|
| [19_native_c](19_native_c/README.md) | C → XUNATIVE archive → Xu static linking. Build `native/native_add.xulib` first, then use the generic build entry point. |
| [20_c_export_lib](20_c_export_lib/README.md) | Exporting static libraries, dynamic libraries, and multi-language FFI calls from Xu. Use the local `Makefile` or `build_and_test.sh`; see README for toolchain requirements. |

## Databases & Standalone Drivers

| Directory | Contents & Run Notes |
|---|---|
| [17_database_postgres](17_database_postgres/README.md) | `database/sql` with PostgreSQL |
| [18_database_mysql](18_database_mysql/README.md) | `database/sql` with MySQL/MariaDB |
| [21_standalone_redis](21_standalone_redis/README.md) | Standalone Redis driver: command encoding, key-value operations, pipelining, and connection pool |
| [22_standalone_sqlite](22_standalone_sqlite/README.md) | Standalone SQLite driver: local database, parameterized queries, and transactions |
| [23_standalone_memcached](23_standalone_memcached/README.md) | Standalone Memcached client: cache read/write and counter operations |
| [24_standalone_nats](24_standalone_nats/README.md) | Standalone NATS client: pub/sub and message exchange |
| [25_standalone_mqtt](25_standalone_mqtt/README.md) | Standalone MQTT client: topic subscription and message publishing |
| [26_standalone_elasticsearch](26_standalone_elasticsearch/README.md) | Standalone Elasticsearch client: indexing, document operations, and connection pool |
| [27_standalone_s3](27_standalone_s3/README.md) | Standalone S3 client: request signing, object storage access, and connection pool |
| [28_test_pools](28_test_pools/README.md) | Unified pool showcase covering Redis, Memcached, NATS, MQTT, Elasticsearch, S3, SQLite, and PostgreSQL |
| [29_standalone_clickhouse](29_standalone_clickhouse/README.md) | Standalone ClickHouse client: queries and connection pool |
| [30_standalone_etcd](30_standalone_etcd/README.md) | Standalone etcd client: key-value operations, leases, and connection pool |
| [31_standalone_mongodb](31_standalone_mongodb/README.md) | Standalone MongoDB client: handshake, document operations, and connection pool |
| [32_standalone_influxdb](32_standalone_influxdb/README.md) | Standalone InfluxDB client: health checks, writes, queries, and connection pool |
| [33_standalone_kafka](33_standalone_kafka/README.md) | Standalone Kafka client: connection checks, message production, consumption, and connection pool |
| [34_standalone_postgres](34_standalone_postgres/README.md) | Standalone PostgreSQL driver: database access and connection pool |
| [35_standalone_mysql](35_standalone_mysql/README.md) | Standalone MySQL driver: database access and connection pool |
| [36_test_sqlite_pool](36_test_sqlite_pool/README.md) | SQLite connection pool reuse and database operations |
| [37_standalone_rabbitmq](37_standalone_rabbitmq/README.md) | Standalone RabbitMQ client: messaging operations and connection pool |
| [38_standalone_qdrant](38_standalone_qdrant/README.md) | Standalone Qdrant client: vector database access and connection pool |
| [39_standalone_consul](39_standalone_consul/README.md) | Standalone Consul client: service access and connection pool |
| [40_standalone_prometheus](40_standalone_prometheus/README.md) | Prometheus text metric generation and Pushgateway connection pool |
| [41_standalone_neo4j](41_standalone_neo4j/README.md) | Standalone Neo4j client: Cypher data operations and connection pool |
| [42_standalone_cassandra](42_standalone_cassandra/README.md) | Standalone Cassandra client: CQL data operations and connection pool |
| [43_standalone_nacos](43_standalone_nacos/README.md) | Standalone Nacos client: service registration, configuration access, and connection pool |
| [44_standalone_chroma](44_standalone_chroma/README.md) | Standalone Chroma client: collection and data operations with connection pool |
| [45_standalone_zookeeper](45_standalone_zookeeper/README.md) | Standalone ZooKeeper client: four-letter commands and connection pool |
| [46_standalone_grpc](46_standalone_grpc/README.md) | Protobuf field encoding, gRPC unary calls, and connection pool |
| [47_standalone_websocket](47_standalone_websocket/README.md) | WebSocket handshake, frame masking, echo, and coroutine connection pool |
| [48_standalone_smtp](48_standalone_smtp/README.md) | Standalone SMTP client: mail transactions and connection pool |
| [49_standalone_dns](49_standalone_dns/README.md) | DNS packet encoding, response parsing, and TCP DNS connection pool |
| [50_standalone_milvus](50_standalone_milvus/README.md) | Standalone Milvus client: collection configuration, vector entities, and connection pool |
| [51_standalone_meilisearch](51_standalone_meilisearch/README.md) | Standalone Meilisearch client: health checks, indexing, document writes, and connection pool |

## WebAssembly

| Directory | Contents & Run Notes |
|---|---|
| [52_wasm](52_wasm/README.md) | Xu → WASM integer arithmetic and frame ABI. Run `make wasm` (requires Node.js); see README for browser preview steps. |

To cross-compile ordinary language examples from the repository root (with `xu` in `PATH`):

```sh
mkdir -p build
xu build 01_hello/main.xu --target linux-x64 -o build/hello_linux_x64
```

## License

Licensed under the [Xu Commercial License 1.0](LICENSE) (free for personal, non-commercial, and evaluation use; commercial, production, and AI/ML training uses require a separate written commercial license — see [xulang.org](https://xulang.org)).
