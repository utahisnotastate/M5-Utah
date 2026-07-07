# Utah 看门狗（主权自动部署器）

**零点击部署：** 在 `projects/` 中保存 `.flux.json`，看门狗通过 USB 将编译后的意图流式传输到 M5Stack。

## 快速开始

1. 一次性：`pip install -e host` 与 `pip install pyserial watchdog`
2. 固件刷写一次：`firmware\flash-cores3.ps1`
3. 双击 **`Start Utah Watchdog.bat`**
4. 编辑或复制项目到 `projects/`（如 `hello.flux.json`）
5. 控制台显示 `[UTAH-WATCHDOG] Streamed ...` 与硬件 ACK

## 工作原理

```
projects/*.flux.json  →  检测文件变更
       →  编译（含 bricks/links 时调用 utah_flux.compiler）
       →  串口 JSON（115200）
       →  M5Kernel 意图管道  →  ACK
```

与 Utah Flux Studio、Ghost Forge 使用相同意图契约，无需浏览器或 GUI。

## 依赖

| 项 | 说明 |
|----|------|
| Python 3.10+ | `py utah_watchdog.py` |
| `watchdog` | 文件系统监听 |
| `pyserial` | USB 连接 |
| M5Stack USB | 同一 COM 口仅一个程序 |

## COM 口规则

启动看门狗前请关闭：UtahClaw、Ghost Forge、Utah Forge、PlatformIO 监视器。

## 故障排除

| 现象 | 处理 |
|------|------|
| `No devices found` | 检查 USB 与 COM 口 |
| `Topology Error` | 修正 `.flux.json` 积木/连线 |
| `Syntax Fracture` | 校验 JSON |
| 无 ACK | 重新刷固件；确认 115200 波特率 |

## 相关文档

- [主权操作包](../../.sovereign/README.md)
- [场图编译器](field-graph-compiler.md)
- [运维手册](operations-runbook.md)
