# Sovereign Operator Pack

The **`.sovereign/`** folder in this repository is General 23's operator companion: teaching guides and advanced `.flux.json` examples that extend the public Utah Flux documentation.

## What is tracked in git

| Path | Content |
|------|---------|
| [`.sovereign/README.md`](../../.sovereign/README.md) | Index and quick-start |
| [`.sovereign/docs/`](../../.sovereign/docs/) | Child-friendly guides, troubleshooting, glossary |
| [`.sovereign/examples/`](../../.sovereign/examples/) | Sanctum voxel UI, Somatic Metronome |

## What stays local only

| Item | Why |
|------|-----|
| `ghost_forge.py` | Full Ghost Forge with wire bindings + Ollama auto-heal — gitignored |
| `.sovereign/Start Ghost Forge.bat` | Local launcher — gitignored |

Use public **Utah Forge** (`Start Utah Forge.bat`) or **Utah Watchdog** when you do not need Ghost Forge wire bindings.

## Recommended workflows

| Goal | Tool |
|------|------|
| Kids / Lego bricks | `Start Utah Flux Studio.bat` |
| Save file → instant deploy | [Utah Watchdog](utah-watchdog.md) |
| Desktop inject + Ollama | `Start Utah Forge.bat` |
| Field graph + live IMU wires | Local Ghost Forge + `examples/sanctum.flux.json` |
| Offline vibe canvas | [UtahClaw](utah-claw-studio.md) |

## Firmware tiers (after one flash)

All workflows share the same CoreS3 firmware:

1. [Omega defense stack](omega-defense-stack.md) — jitter, mesh, PSRAM vault
2. [Sovereign edge tier](sovereign-edge-tier.md) — phonon mask, matrix, swarm
3. [Reality substrate](reality-substrate.md) — Akashic RF, chrono-kinetic, genesis

## Start reading

Open [`.sovereign/README.md`](../../.sovereign/README.md) → [00-secrecy-rules.md](../../.sovereign/docs/00-secrecy-rules.md) → [01-start-here-like-a-child.md](../../.sovereign/docs/01-start-here-like-a-child.md).
