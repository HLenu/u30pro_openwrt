<div align="center">

# U30 Pro & F50 Pro · OpenWrt

**为中兴 U30 Pro 和 F50 Pro（T780）打造的 OpenWrt 固件**

5G 网络 · Wi-Fi 6 · 蓝牙网关 · 网页管理 · 原生信息屏

[固件下载](#固件下载) · [功能介绍](#功能介绍) · [安装与更新](#安装与更新) · [源码构建](#源码构建) · [更新记录](CHANGELOG.md) · [问题反馈](https://github.com/kanoqwq/u30pro_openwrt/issues)

</div>

## 项目简介

让 Pro 系列随身 Wi-Fi 运行 OpenWrt，保留 Android，通过网页管理蜂窝网络、
无线热点、蓝牙和设备设置。U30 Pro 同时支持机身触摸屏，可直接查看网络、流量与电池状态。

基于 **OpenWrt 25.12.5 / Linux 6.12.94**，采用 Pro 系列原生硬件驱动，持续维护与更新。

## 固件下载

**[夸克网盘 · op系统](https://pan.quark.cn/s/c5627a401fca)**　提取码：`Z14a`

下载对应机型的完整固件 ZIP，安装工具随包提供：

- **U30 Pro**：`u30pro-openwrt-*.zip`
- **F50 Pro（T780）**：`f50pro-openwrt-*.zip`

## 支持机型

| 机型 | 型号 | 管理方式 | 固件包 |
| --- | --- | --- | --- |
| **U30 Pro** | MU5358 | 网页 + 机身触摸屏 | `u30pro-openwrt-*.zip` |
| **F50 Pro（T780）** | MU3356 | 网页 | `f50pro-openwrt-*.zip` |

F50 Pro 无屏幕、无电池；屏幕、电池与充电相关功能仅在 U30 Pro 上提供。
不同板型的内置／外置 SIM 卡组合分别适配。**请按实际机型选择固件包。**

## 功能介绍

| | 功能 |
| --- | --- |
| **蜂窝网络** | 4G / 5G 联网、IPv4 / IPv6、频段锁定、射频开关、数据漫游与高铁模式提示 |
| **SIM 管理** | 内置／外置卡源选择、双卡切换、PIN / PUK 解锁、PIN 开关与修改 |
| **Wi-Fi** | Wi-Fi 6 热点、Wi-Fi 中继、无线参数设置；电池机型支持空闲自动休眠与唤醒 |
| **蓝牙** | 网页扫描、配对、连接、BLE 与串口操作、网关及实验广播；默认关闭 |
| **短信** | 短信收发与转发 |
| **流量管理** | 按卡统计、套餐与余量、流量告警、达量断网、报表及定时重启网络 |
| **设备管理** | CPU 调频、温控、USB 模式、NFC Wi-Fi 标签及实体按键自定义 |
| **U30 Pro 屏幕** | 网络与流量信息、快捷控制、壁纸与主题、电池历史、关机充电 |
| **电池与充电** | 电量、电流与功率显示、历史曲线、充电管理与直供电设置（U30 Pro） |
| **安装与更新** | Windows / macOS / Android 安装工具、Diff Studio、网页系统补丁 |

## 界面预览

### 网页看板

![U30 Pro 网页看板：信号、实时网速、流量与设备状态](docs/images/screenshots/dashboard.png)

<details>
<summary>蜂窝网络 · 频段与小区锁定</summary>

![蜂窝网络：VoLTE、VoNR、频段选择与小区锁定](docs/images/screenshots/cellular.png)

</details>

<details>
<summary>短信 · 会话与收发</summary>

![短信：会话列表、聊天记录与发送](docs/images/screenshots/sms.png)

</details>

<details>
<summary>电池管理 · 电量历史与充电设置（U30 Pro）</summary>

![U30 Pro 电池管理：电量、充电状态、历史曲线与充电上限](docs/images/screenshots/battery.png)

</details>

### U30 Pro 信息屏

以下为信息屏示例界面。

<table>
  <tr>
    <th align="center">主屏</th>
    <th align="center">主屏 · 高铁模式</th>
  </tr>
  <tr>
    <td align="center"><img src="docs/images/screenshots/panel-home.png" alt="U30 Pro 主屏：时间、运营商、信号、实时网速与电量" width="240"></td>
    <td align="center"><img src="docs/images/screenshots/panel-home-rail.png" alt="U30 Pro 主屏：高铁模式图标" width="240"></td>
  </tr>
</table>

<table>
  <tr>
    <th align="center">流量概览</th>
    <th align="center">套餐详情</th>
    <th align="center">快捷控制</th>
  </tr>
  <tr>
    <td align="center"><img src="docs/images/screenshots/panel-traffic.png" alt="流量概览：今日用量与套餐剩余" width="240"></td>
    <td align="center"><img src="docs/images/screenshots/panel-plan.png" alt="套餐详情：当前卡源与本周期余量" width="240"></td>
    <td align="center"><img src="docs/images/screenshots/panel-controls.png" alt="快捷控制：Wi-Fi、数据、息屏、重新拨号与电源" width="240"></td>
  </tr>
</table>

## 安装与更新

### 首次安装

1. 从[固件下载](#固件下载)获取对应机型的完整固件 ZIP，解压后运行包内安装器。
2. 按安装器提示连接设备，核对备份、分区和安装计划。
3. 完成安装后进入 OpenWrt，通过网页或 U30 Pro 机身屏幕管理设备。

提供 **Windows、Apple Silicon macOS 和 Android** 安装工具。
安装器按本机情况识别 Android / OpenWrt 槽位，并构造配套启动镜像。
OpenWrt 使用独立的 `mu300root` 分区，保留 Android 系统。

> 请通过安装器处理配套启动镜像，不要单独刷入包内的 `boot-linux.img`。

### 日常更新

通过网页 **系统补丁** 或 **Diff Studio** 生成、应用差分更新，保留用户配置、插件和数据。
完整固件 ZIP 与差分补丁用途不同，请按页面提示选择对应操作。

## 源码构建

支持 Linux x86_64，Windows 可使用 WSL2。安装[构建依赖](docs/BUILD.zh-CN.md)后执行：

```sh
git clone -c core.autocrlf=false --recurse-submodules https://github.com/kanoqwq/u30pro_openwrt.git
cd u30pro_openwrt
sudo python3 tools/build-release.py build --workspace "$HOME/openwrt-build" --jobs 4 --label public-build
```

默认构建 U30 Pro，可通过参数选择其他构建目标：

| 目标 | 附加参数 |
| --- | --- |
| F50 Pro（T780） | `--profiles f50pro-6.12` |
| 两款机型 | `--profiles all` |

固件输出至 `release/`，后续构建复用同一工作区。
完整步骤见[构建指南](docs/BUILD.zh-CN.md)。

## 文档

- [更新记录](CHANGELOG.md)
- [U30 Pro 硬件适配](docs/U30PRO-PORT.zh-CN.md)
- [F50 Pro 硬件适配与卡源拓扑](docs/F50PRO-PORTING.zh-CN.md)
- [U30 Pro 双卡与硬件版本](docs/U30PRO-SIM-TOPOLOGY-20261103.zh-CN.md)
- [电池历史与统计](docs/U30PRO-BATTERY-HISTORY.zh-CN.md)
- [源码构建](docs/BUILD.zh-CN.md) · [本地构建与缓存](docs/LOCAL-BUILD.zh-CN.md)

## 来源与致谢

本项目基于 [kanoqwq/mu300-linux](https://github.com/kanoqwq/mu300-linux) 的
`minikano-openwrt-feats` 分支发展，保留完整历史并独立维护。
特别感谢 **[@33333s](https://github.com/33333s)**：本项目使用了其
[U30pro-openwrt](https://github.com/33333s/U30pro-openwrt) 项目的屏幕程序和部分硬件驱动，
并在此基础上继续适配与开发。感谢作者的开源贡献！

也感谢社区用户的测试、问题反馈与代码贡献。

安装器与差异更新工具由 [openwrt-tools](https://github.com/kanoqwq/openwrt-tools)
提供。原生源码来源与适配记录见
[reference.json](devices/u30pro/reference.json) 和 [adaptations.json](devices/u30pro/adaptations.json)。
各部分保留原作者版权，并遵循各文件的许可证及 SPDX 标记。
