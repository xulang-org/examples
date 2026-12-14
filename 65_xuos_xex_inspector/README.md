# 65 — XuOS `.xex` 原生可执行镜像校验器、能力权限衰减与 XUNP 协议

宿主机可直接运行的 XuOS 内核核心机制参考实现与二进制检验工具（亦可传入真实 `--target=xuos-x64` / `--target=xuos-rv32` 编译产物路径进行检验）：

- **`.xex` 原生可执行格式构建与严格校验**：验证 128 字节 `XEX\0` 头部、48 字节段表描述符、零页保护（`vaddr_rva >= 0x1000`）、严格 **W^X（写异或执行）** 策略、PIE 重定位表以及逐 4 KiB 页 SHA-256 完整性签名（并验证篡改页与 W^X 违规被立即拦截）
- **XuCore 能力句柄表单调权限衰减（Capability Attenuation）**：验证 `HANDLE_DUP` 剥离 `RIGHT_WRITE` 后任何写入或越权提权请求均返回 `KERR_ACCESS_DENIED (-4)`，伪造句柄返回 `KERR_BAD_HANDLE (-3)`
- **XUNP v1 (`CRC-16/CCITT-FALSE 0x1021`) 帧协议**：验证 XuOS 跨核/嵌入式共享内存环上的线速组帧、CRC 校验与比特翻转丢包保护

## 运行

```sh
make run EXAMPLE=65_xuos_xex_inspector
```
