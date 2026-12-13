# 67 — XuOS Ring 3 Darwin / XNU 混合人格用户态程序 (`$freestanding`)

演示 **XuOS** 混合微内核上的 **Darwin / XNU 兼容子系统**（`SYSCALL_CLASS_MACH = 0x01000000+` 与 `SYSCALL_CLASS_UNIX = 0x02000000+`）纯 Xu 零运行时（`$freestanding`）Ring 3 用户态程序：

- **64-bit Darwin CommPage (`0x00007FFFFFE00000`)**：SeqLock 无锁保护的 **0-syscall `mach_absolute_time()`** 纳秒级单调时钟（直接结合硬件 `arch.rdtsc()` 换算）
- **Darwin BSD `sysctl` (`0x020000CA`)**：读取内核类型 `KERN_OSTYPE ("Darwin")` 与硬件型号 `HW_MODEL`
- **XNU Mach Traps (`0x01000000+`)**：`task_self`、`host_self`、`reply_port`、`mach_msg_trap` 内联 RPC 以及 4 KiB **Out-of-Line (`MACH_MSG_VIRTUAL_COPY`)** 零拷贝写时复制（CoW）页描述符传输与缺页分裂验证
- **BSD `kqueue` / `kevent64` 与 Apple Seatbelt MAC 沙箱 (`0x0200017D`)**：多路复用管道读事件与 `EVFILT_USER` 用户事件，以及 `kSBXProfileNoWriteExceptTemporary` 强制访问控制策略验证

## 构建与校验

```sh
make check EXAMPLE=67_xuos_darwin_mach
make build EXAMPLE=67_xuos_darwin_mach
make run   EXAMPLE=67_xuos_darwin_mach
```
