# Utah Studio（统一 GUI）

一个浏览器应用完成全部工作 — **无需命令行**。

## 启动

1. 首次运行 **`Install Utah Studio.bat`**。
2. 双击 **`Start Utah Studio.bat`**。
3. 浏览器打开 **http://127.0.0.1:8780**。

## 面板

| 面板 | 替代 |
|------|------|
| 仪表盘 | 各工具状态汇总 |
| 构建 | Utah Flux Studio（积木 IDE） |
| 刷写固件 | `firmware/flash-cores3.ps1` |
| 部署 | 从 `projects/` 推送 |
| Vibe（Ollama） | UtahClaw 意图画布 |
| 发现 | 全知甲板 |
| 看门狗 | `Start Utah Watchdog.bat` |

## 首次硬件

1. 插入 M5Stack CoreS3（USB，VID `303A`）。
2. 打开 **Flash firmware** → **Flash CoreS3 now**。
3. 若失败：按住 **LEFT**，点 **RESET**，松开后再刷写。
4. 在仪表盘 **Connect device**。
5. 用 **Build** 或 **Deploy** 下发意图。

## 设计

Material Dashboard 风格**浅色主题**（白卡片、`#f0f2f5` 背景、靛蓝强调色 `#5e72e4`）。

## 技术

- 服务：`host/utah_flux/unified_studio.py`
- 界面：`host/utah_flux/static/unified/`
- 入口：`utah-studio`（`pip install -e "host[studio]"`）

旧端口（8765、8024、8000）仍可用；日常使用推荐 Utah Studio。
