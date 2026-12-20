# 68 — XuOS Ring 3 XuCore 原生能力微内核用户态程序 (`$freestanding`)

演示 **XuOS** 原生 **XuCore 能力微内核 ABI**（`SYSCALL_CLASS_XUCORE = 0x03000000+`，零 POSIX / Linux / Darwin 兼容层依赖）的纯 Xu `$freestanding` Ring 3 用户态程序：

- **`XU_SYS_INFO` (`0x03000001`) 与 `XU_SYS_CLOCK_NOW` (`0x03000002`)**：验证 `"XUCORE01"` 微内核签名、空闲物理帧计数与单调硬件节拍
- **`OBJ_VMO` 双层基数树虚拟内存对象与单调能力权限衰减**：通过 `XU_SYS_VMO_CREATE` 创建共享物理页并映射读写，再通过 `XU_SYS_HANDLE_DUP` 剥离 `RIGHT_WRITE`，验证任何写映射或反向提权均被微内核以 `KERR_ACCESS_DENIED (-4)` 拦截
- **`XuChannel` 零拷贝能力句柄传输 + `WaitSet` 事件驱动多路复用**：在 `XU_SYS_CHAN_SEND` 消息上附带受限 `OBJ_VMO` 能力句柄，通过 `XU_SYS_WAITSET_POLL` 唤醒对端并在接收端执行零拷贝只读映射
- **`XuRing` 共享内存异步提交环 (`0x03000090+`)**：单次 `XU_SYS_RING_ENTER` 批量提交多条 SQE 并收割 CQE

## 构建与校验

```sh
make check EXAMPLE=68_xuos_xucore_cap
make build EXAMPLE=68_xuos_xucore_cap
make run   EXAMPLE=68_xuos_xucore_cap
```
