# 66 — XuOS Hosted 原生 `.xex` 应用 (`--target=xuos-x64`)

演示面向 **XuOS** 操作系统（`OS_XUOS` / `xuos-x64` 目标）编译的纯 Xu 原生 `.xex` 用户态应用，直接调用 Xu 运行时与 XuCore 微内核协同设计的零系统调用快路径：

- **0-syscall `XexStartInfo` 与硬件单调时钟**：`runtime.goos() == "xuos"`、`time.now()` 内联 `RDTSC` 读取、`os.getpid()` 与 `os.num_cpu()`
- **`OBJ_VMO` 零系统调用共享内存视图与 O(1) Copy-on-Write 克隆**：`runtime.xuos_vmo_create`、`runtime.xuos_vmo_map`、`runtime.xuos_view_write_str` / `read_str` 与 `runtime.xuos_vmo_clone_cow` 写时复制隔离
- **跨协程 `XuChannel` 能力传递与单调权限衰减**：使用 `runtime.xuos_handle_dup` 剥离写权限后通过 `runtime.xuos_chan_send` 传递 `OBJ_VMO` 句柄，接收协程验证读取成功且写入被微内核拒绝（`-4 KERR_ACCESS_DENIED`）
- **64B 缓存行隔离的无锁 SPSC 共享内存环 (`XUSHMRNG`) 与 `XuRing` SQPOLL 直接 VMO 文件 I/O**

## 构建与校验

在 macOS / Linux 宿主机执行 `make run EXAMPLE=66_xuos_hosted_app` 时，构建脚本会使用 `--target xuos-x64` 交叉编译生成 `build/66_xuos_hosted_app.xex`，并自动调用 `65_xuos_xex_inspector` 对产出的真实 `.xex` 可执行文件执行 `XEX\0` 头部、`W^X` 段表及逐 4 KiB 页 SHA-256 完整性校验：

```sh
make check EXAMPLE=66_xuos_hosted_app
make build EXAMPLE=66_xuos_hosted_app
make run   EXAMPLE=66_xuos_hosted_app
```
