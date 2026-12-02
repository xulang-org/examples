# 53_esp32_ui: ESP32 裸机系统与嵌入式现代 UI

本示例展示 Xu 语言在 ESP32 芯片上的裸机运行、硬件外设驱动、无线电子系统（Wi-Fi 2.4GHz 扫描、动态 DHCP 分配 / 静态 IP、BLE 5.0 广播）以及 ST7789 彩色液晶屏上的现代组件化 UI 仪表盘渲染。

## 核心特性

- **一种芯片，一个目录**：芯片硬件 HAL 位于 `src/embedded/chips/esp32/`，严格与外设驱动、UI 表现层解耦。
- **Wi-Fi 扫描与列表显示**：支持 2.4GHz 信道（1~13）AP 扫描，并在液晶屏与串口控制台完整列出网络名称（SSID）、信道（CH）、信号强度（RSSI dBm）与加密类型（WPA2 / WPA3 / OPEN）。
- **动态 IP 处理（IP 不写死）**：
  - 默认启用动态 DHCP 租约算法，根据连接网络自动协商动态分配 IP、子网网关与 DNS。
  - 支持 `wifi.config_static_ip(ip, gateway, netmask, dns)` 配置用户指定的静态 IP。
  - SoftAP 模式下支持动态客户端 DHCP 租约池分配（`wifi.allocate_client_ip()`）。
- **现代嵌入式 UI 组件**：状态栏 Badge 徽章、Station 状态卡片、遥测卡片、Wi-Fi 扫描列表卡片与分割线。

## 架构分层

1. **芯片层 (`#embedded/chips/esp32`)**：
   - 寄存器映射与看门狗管理（`esp32.init()`）
   - GPIO & IO_MUX 模式配置与 MMIO 矩阵路由
   - UART0 串口控制台驱动（`esp32.uart_println()`, `esp32.uart_print_int()`）
   - Wi-Fi 射频初始化、扫描与连接（`esp32.wifi_create()`, `wifi.scan()`, `wifi.connect()`）
   - 蓝牙 BLE 控制器与 GAP 广播（`esp32.ble_create()`）
2. **驱动层 (`#embedded/drivers`)**：
   - ST7789 2.8 寸 TFT 液晶屏驱动（`drivers.st7789_create()`）
3. **UI 与图形层 (`#embedded/ui`)**：
   - 画布抽象（`ui.display_from_lcd()`）与 RGB565 调色板
   - 8x8 ASCII 点阵字库渲染
   - 现代 UI 组件库：`ui.card`, `ui.badge`, `ui.progress_bar`, `ui.switch_widget`, `ui.button`, `ui.label`, `ui.divider`

## 硬件连接（ESP32-2432S028 / CYD）

| 信号 | ESP32 GPIO | 说明 |
|---|---|---|
| LCD SCK | GPIO 14 | SPI 时钟线（HSPI SCLK） |
| LCD MOSI | GPIO 13 | SPI 数据线（HSPI MOSI） |
| LCD CS | GPIO 15 | 屏幕片选线（低电平有效） |
| LCD DC | GPIO 2 | 数据/命令选择线（0=CMD, 1=DATA） |
| LCD BL | GPIO 21 | 背光控制（高电平点亮） |
| Status LED | GPIO 17 | 绿色指示灯（低电平点亮） |

## 快速构建与烧录

确保电脑已连接 ESP32 设备（默认串口为 `/dev/cu.usbserial-2110`）：

```sh
# 1. 编译为原生 Xtensa LX6 ELF 可执行文件
make build

# 2. 打包为 ESP32 多段固件映像
make pack

# 3. 烧录至 ESP32 开发板
make flash

# 4. 打开串口监视器
make monitor
```

## 运行输出

串口控制台实时日志：
```text
[XU] Initializing Embedded UI on ST7789...
[XU] Initializing Wi-Fi...
[Wi-Fi] Scanning 2.4GHz channels (1-13)...
[Wi-Fi] Scan complete, found 4 networks:
  [#1] Home_Mesh_AP  RSSI: -48 dBm  CH: 1  AUTH: WPA2  BSSID: 24:0A:C4:5E:1B:01
  [#2] Office_Mesh_5G  RSSI: -58 dBm  CH: 6  AUTH: WPA2  BSSID: 70:3A:51:2C:99:A4
  [#3] IoT_Gateway  RSSI: -72 dBm  CH: 11  AUTH: WPA3  BSSID: 94:B9:7E:11:82:F0
  [#4] Guest_Open  RSSI: -82 dBm  CH: 6  AUTH: OPEN  BSSID: 38:2B:78:44:D0:12
[Wi-Fi] Connecting to target network...
[Wi-Fi] Connected to SSID: Home_Mesh_AP
[Wi-Fi] Dynamic DHCP IP: 192.168.1.105
[Wi-Fi] Gateway: 192.168.1.1
[Wi-Fi] Signal RSSI: -52 dBm
[XU] Initializing Bluetooth BLE...
[BLE] Advertising Active, Device: XU-ESP32-BLE, UUID: 0xFEAA, MAC: 20:50:0D:E9:83:C2
[XU] Calling drivers.st7789_create & init...
[XU] Embedded UI rendering complete!
```

液晶屏幕上将完整绘制包含状态栏（ONLINE 徽章）、STATION 动态 IP 卡片、遥测卡片以及包含 4 个 AP 的详细 Wi-Fi 扫描列表（带信号和安全徽章）。
