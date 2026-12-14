# 69 — XuOS 32-bit 嵌入式 RISC-V 原生 `.xex` 应用 (`--target=xuos-rv32`)

演示面向 32 位嵌入式微控制器（如 **ESP32-P4** / **RISC-V RV32IMAC**，带硬件 NAPOT PMP / Cortex-M PMSAv7 MPU 物理内存保护域）编译的纯 Xu 原生 `.xex` 应用（`XEX_ARCH_RISCV32 = 3`）：

- **32 位 `OS_XUOS` 托管运行时与 64 位整数对（`--allow-int64-pairs`）**：验证 `runtime.goos() == "xuos"`、`runtime.goarch() == "riscv32"` 以及基于 `XU_SYS_VMAR_ALLOC` 的动态切片扩容
- **PMP/MPU 硬件保护域下的 `XuChannel` 引导能力与 `OBJ_VMO` O(1) CoW 分裂**：从 `runtime.xuos_boot_chan_handle()` 接收初始 VMO 能力句柄，执行只读共享映射与写时复制物理帧分裂
- **嵌入式双向无锁 `XUSHMRNG` 共享内存环与单调权限衰减校验**

## 构建与校验

在宿主机执行 `make run EXAMPLE=69_xuos_embedded_rv32` 时，脚本将交叉编译出 `build/69_xuos_embedded_rv32.xex`（`arch=3`），并调用 `65_xuos_xex_inspector` 校验 32 位 `.xex` 头部、PIE 重定位项、`W^X` 段权限及全部 4 KiB 页 SHA-256 摘要：

```sh
make check EXAMPLE=69_xuos_embedded_rv32
make build EXAMPLE=69_xuos_embedded_rv32
make run   EXAMPLE=69_xuos_embedded_rv32
```
