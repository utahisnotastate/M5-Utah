# 主权操作包（Sovereign Operator Pack）

仓库中的 **`.sovereign/`** 是 General 23 的操作员配套资料：教学指南与进阶 `.flux.json` 示例，扩展公开 Utah Flux 文档。

## 纳入 git 的内容

| 路径 | 内容 |
|------|------|
| [`.sovereign/README.md`](../../.sovereign/README.md) | 索引与快速开始 |
| [`.sovereign/docs/`](../../.sovereign/docs/) | 儿童向指南、故障排除、术语表 |
| [`.sovereign/examples/`](../../.sovereign/examples/) | Sanctum 体素 UI、Somatic Metronome |

## 仅保留在本机

| 项 | 原因 |
|----|------|
| `ghost_forge.py` | 完整 Ghost Forge（连线绑定 + Ollama 自愈）— 已 gitignore |
| `.sovereign/Start Ghost Forge.bat` | 本地启动器 — 已 gitignore |

无需 Ghost Forge 连线时，请用公开工具 **Utah Forge** 或 **Utah 看门狗**。

## 推荐工作流

| 目标 | 工具 |
|------|------|
| 儿童 / 乐高积木 | `Start Utah Flux Studio.bat` |
| 保存文件即部署 | [Utah 看门狗](utah-watchdog.md) |
| 桌面注入 + Ollama | `Start Utah Forge.bat` |
| 场图 + 实时 IMU 连线 | 本地 Ghost Forge + `examples/sanctum.flux.json` |
| 离线氛围画布 | [UtahClaw](utah-claw-studio.md) |

## 固件层级（刷写一次后）

1. [Omega 防御栈](omega-defense-stack.md)
2. [主权边缘层](sovereign-edge-tier.md)
3. [现实基底](reality-substrate.md)

## 阅读顺序

打开 [`.sovereign/README.md`](../../.sovereign/README.md) → [00-secrecy-rules.md](../../.sovereign/docs/00-secrecy-rules.md) → [01-start-here-like-a-child.md](../../.sovereign/docs/01-start-here-like-a-child.md)。
