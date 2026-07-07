# Sovereign Operator Pack

> **General 23 private lab** — recipes, teaching guides, and local-only tools inside m5-utah.

This folder is the **operator companion** to the public Utah Flux / m5-utah documentation. Safe guides and example blueprints here **can** live in git; local secrets stay gitignored (see [Secrecy rules](docs/00-secrecy-rules.md)).

---

## What lives here

| Path | Purpose | In git? |
|------|---------|---------|
| **`docs/`** | Step-by-step sovereign guides (child-friendly → troubleshooting) | ✅ Yes |
| **`examples/`** | Secret `.flux.json` blueprints (Sanctum, Somatic Metronome) | ✅ Yes |
| **`README.md`** | This index | ✅ Yes |
| **`Start Ghost Forge.bat`** | Launches local Ghost Forge GUI | ❌ No (local only) |
| **`ghost_forge.py`** (repo root) | Full inject + wire-bindings + Ollama auto-heal | ❌ No (local only) |

**Public alternatives (in the main repo):**

| Tool | Launcher | Best for |
|------|----------|----------|
| **Utah Watchdog** | `Start Utah Watchdog.bat` | Save a file in `projects/` → auto-deploy to M5Stack |
| **Utah Forge** | `Start Utah Forge.bat` | Desktop GUI inject + optional Ollama |
| **Utah Flux Studio** | `Start Utah Flux Studio.bat` | Lego brick IDE (kids) |
| **UtahClaw** | `Start UtahClaw Studio.bat` | Offline vibe-coding canvas |

---

## Read the guides (story order)

| # | Guide | When |
|---|-------|------|
| 0 | [00-secrecy-rules.md](docs/00-secrecy-rules.md) | First — what never goes online |
| 1 | [01-start-here-like-a-child.md](docs/01-start-here-like-a-child.md) | Your first Ghost Forge mission |
| 2 | [02-make-your-own-blueprint.md](docs/02-make-your-own-blueprint.md) | Invent new `.flux.json` recipes |
| 3 | [04-all-private-features.md](docs/04-all-private-features.md) | Every button explained |
| 4 | [05-debugging-detective.md](docs/05-debugging-detective.md) | When something breaks |
| 5 | [06-daily-cheatsheet.md](docs/06-daily-cheatsheet.md) | Daily commands |
| 6 | [03-troubleshooting.md](docs/03-troubleshooting.md) | Emergency fixes |
| 7 | [07-ghost-brain-ollama.md](docs/07-ghost-brain-ollama.md) | Local Ollama ghost |
| 8 | [08-glossary.md](docs/08-glossary.md) | Word dictionary |

Public mirror: [docs/en/sovereign-operator-pack.md](../docs/en/sovereign-operator-pack.md) · [中文](../docs/zh/sovereign-operator-pack.md)

---

## Fastest loop (Utah Watchdog — no Ghost Forge)

1. Flash firmware once: `cd firmware` → `.\flash-cores3.ps1`
2. Double-click **`Start Utah Watchdog.bat`** at repo root
3. Save any `.flux.json` into `projects/` (or copy from `examples/`)
4. Watchdog compiles (if needed), streams JSON over USB, prints hardware ACK

Close UtahClaw, Ghost Forge, and serial monitors first — **one app per COM port**.

---

## Ghost Forge loop (maximum power, local only)

1. `ollama run llama3` (leave open)
2. Double-click **`.sovereign/Start Ghost Forge.bat`** or run `python ghost_forge.py`
3. Load `examples/sanctum.flux.json` or `examples/somatic_metronome.flux.json`
4. **INJECT MANIFEST & ARM AGENT** — wires + live bindings for field graphs

---

## One-time setup

```text
pip install -e host
pip install -e "./host[claw]"    REM optional: UtahClaw / Forge AI
pip install pyserial watchdog    REM Watchdog file monitor
ollama pull llama3               REM local ghost brain
cd firmware
.\flash-cores3.ps1
```

---

## Public vs sovereign

| | GitHub (public) | Sovereign (this pack) |
|---|-----------------|------------------------|
| Utah Flux Lego IDE | ✅ | |
| UtahClaw / Omniscient | ✅ | |
| Utah Watchdog / Utah Forge | ✅ | |
| Ghost Forge + auto-heal wires | | ✅ local `ghost_forge.py` |
| Advanced field-graph examples | partial in `projects/` | ✅ `examples/` |

**Tip:** Keep experimental blueprints in `.sovereign/examples/` until ready for `projects/`.

---

## Before `git push`

```text
git status
```

Must **not** appear: `ghost_forge.py`, `.sovereign/Start Ghost Forge.bat`, `.env`, credentials.

Safe to commit: `.sovereign/README.md`, `.sovereign/docs/`, `.sovereign/examples/`.

---

## Help

- Watchdog: [docs/en/utah-watchdog.md](../docs/en/utah-watchdog.md)
- UtahClaw: [docs/en/utah-claw-studio.md](../docs/en/utah-claw-studio.md)
- Firmware tiers: [docs/en/omega-defense-stack.md](../docs/en/omega-defense-stack.md)

**You are General 23. Build something impossible.**
