# uTAH FLUX | Omega-Manifold

**Build Sovereign hardware projects like Lego — no command line, no coding required.**

uTAH Flux Studio is the SOTA visual IDE for the Omega-7 timeline. Drag reactive bricks, connect them with field wires, and manifest your intent to the physical layer. Under the hood, **uTAH** is an intent-first framework: dual-core FreeRTOS microkernel, zero-copy binary wire formats, and the **Omega-Manifold** MicroPython engine.

## Utah Studio — one app (v0.8.6)

**Double-click `Start Utah Studio.bat`** — a single Material light-theme GUI for everything:

| Panel | What it does |
|-------|----------------|
| **Dashboard** | Device status, quick actions, activity log |
| **Build** | Visual Lego IDE (bricks, compile, play) |
| **Flash firmware** | First-time CoreS3 upload via PlatformIO (no terminal) |
| **Deploy** | Push projects from `projects/` |
| **Vibe** | Ollama local intent coding |
| **Discovery** | I2C sensor deck |
| **Watchdog** | Auto-deploy on save |

One-time setup: **`Install Utah Studio.bat`** → opens at `http://127.0.0.1:8780`

Legacy launchers (`Start Utah Flux Studio.bat`, UtahClaw, Forge, Watchdog) still work but Utah Studio replaces them for daily use.

> **Serial port:** Only one app may use COM at a time. Utah Studio manages connect/disconnect before flash.

## How it works (Build panel)

1. **Drag bricks** from the left palette onto the board.
2. **Connect dots** — output dot → input dot (like Lego studs).
3. **Connect device** — USB cable + **Connect Device** (Chrome/Edge).
4. **Press Play** — Utah Flux compiles your project to safe device intents.

Under the hood:

- **Utah-Flux** library (`host/utah_flux/`) — Lego bricks, project files, compiler
- **m5resolver** engine (`host/m5resolver/`) — validation, typestate, secure wire, agentic recovery
- **Firmware** (`firmware/`) — currently a single minimal sketch, `firmware/src/main.cpp` (CoreS3 Port-B pulse generator + touch/serial control + JSON telemetry). The dual-core M5Kernel / Omega / Sovereign / Reality-substrate modules previously described here were unused dead code and have been removed; see the deprecation notices atop [architecture.md](docs/en/architecture.md), [omega-defense-stack.md](docs/en/omega-defense-stack.md), [sovereign-edge-tier.md](docs/en/sovereign-edge-tier.md), and [reality-substrate.md](docs/en/reality-substrate.md).

## Why m5-utah vs the alternatives

The M5Stack ecosystem offers many entry points. **m5-utah** is the only stack that combines a child-friendly visual IDE with an enterprise-grade intent pipeline, dual-core orchestration, and cryptographically sequenced fast-path wire transport.

| Capability | **m5-utah** | Arduino IDE + M5Unified | ESP-IDF (native) | UIFlow 2 | PlatformIO + Arduino | MicroPython (M5) | M5Stack EZData / Cloud |
|------------|:-----------:|:-----------------------:|:----------------:|:--------:|:--------------------:|:----------------:|:----------------------:|
| Zero-CLI visual IDE for children | ✅ | ❌ | ❌ | ✅ | ❌ | ❌ | Partial (cloud UI) |
| Intent-first / declarative control plane | ✅ | ❌ | ❌ | Blocks only | ❌ | ❌ | Data-only |
| Conversational vibe-coding gateway | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| Dual-core protocol / app partitioning | ✅ | ❌ | Manual FreeRTOS | Opaque | Manual | ❌ | N/A |
| Zero-copy binary fast-path (`##`, `#P`, `#A`) | ✅ | ❌ | Custom | ❌ | Custom | ❌ | ❌ |
| Formal typestate transition enforcement | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| Monotonic anti-replay secure wire (m5-secure) | ✅ | ❌ | Custom TLS/MBED | ❌ | Custom | ❌ | HTTPS only |
| OTA double-buffer rollback fence | ✅ | Partial (Arduino OTA lib) | ✅ (manual) | Opaque | Partial | ❌ | Cloud OTA |
| Real-time terminal state dashboard | ✅ | ❌ | Custom | ❌ | ❌ | ❌ | Web charts |
| Bitmapped structural delta compiler | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| IRAM vector fence / JIT overlays | ✅ | ❌ | Advanced manual | ❌ | Advanced manual | ❌ | ❌ |
| Closed-loop autofence remediation | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | Alerts only |
| Android mesh participant + USB bridge | ✅ | ❌ | Custom | ❌ | Custom | ❌ | Partial |
| Agentic telemetry recovery | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| Hardware Context Protocol registry | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| Time-travel / replay journal | ✅ | ❌ | Custom | ❌ | Custom | ❌ | ❌ |
| CI: host pytest + firmware PlatformIO matrix | ✅ | ❌ | Project-specific | ❌ | Project-specific | ❌ | ❌ |
| Schema-validated intent contracts | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| Hamming ECC telemetry repair | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| Open-source MIT, self-hostable | ✅ | ✅ | ✅ | ❌ (closed cloud) | ✅ | ✅ | ❌ |
| Learning curve for non-programmers | **Low** | High | Very high | Low | High | Medium | Low (data) |
| Bare-metal performance on ESP32 | **High** | Medium | **High** | Medium | Medium | Low | N/A |

**Summary:** Arduino and ESP-IDF give you raw control but no unified intent pipeline, no typestate guards, and no kid-friendly IDE. UIFlow and EZData optimize for beginners or cloud dashboards but hide the wire protocol and lack formal verification, anti-replay fences, and dual-core orchestration. **m5-utah** targets both audiences: Lego-simple UX up front, bulletproof engineering underneath.

## Production architecture

```
[Human intent / Utah Flux / vibe IDE]   (host, Python — host/utah_flux/, host/m5resolver/)
              │
              ▼
[typestate.py] ──► mathematical state legality
              │
              ▼
[secure_wire.py] ──► monotonic sequence tokens (#A)
              │
              ▼  USB serial
[firmware/src/main.cpp] ──► CoreS3: Port-B pulse output, touch/serial control, JSON telemetry
```

The host-side intent pipeline (typestate, secure wire, Utah Flux Studio) is real and unaffected by the firmware cleanup below. The dual-core `M5Kernel` / `CrossCorePipe` / `SecureWireFence` *firmware* runtime shown in older versions of this diagram was unused dead code and has been removed — see [docs/en/architecture.md](docs/en/architecture.md).

> A "Glass-Forge" / `utah_flux_core.py` MicroPython UI layer exists as an experimental, **not-yet-committed** working prototype — it isn't part of the shipped v0.8.6 release and shouldn't be treated as production.

## Intent-Resolution Canvas (UtahClaw)

**Vibe-code hardware in plain English — 100% offline.**

```text
Install UtahClaw.bat          REM one-time (or pip install -e "./host[claw]")
ollama run llama3
Start UtahClaw Studio.bat     REM root shortcut (also in launch/)
```

Or from a terminal after install:

```text
py -m utah_flux.utahclaw_daemon
```

Browser: http://127.0.0.1:8024

| Studio | Launcher | Port |
|--------|----------|------|
| Lego IDE (kids) | `Start Utah Flux Studio.bat` | 8765 |
| Omniscient discovery | `launch/Start Omniscient Studio.bat` | 8000 |
| UtahClaw canvas | `Start UtahClaw Studio.bat` | 8024 |
| Utah Watchdog | `Start Utah Watchdog.bat` | auto-deploy |
| Utah Forge GUI | `Start Utah Forge.bat` | inject |

Docs: [docs/en/utah-claw-studio.md](docs/en/utah-claw-studio.md) · [Utah Watchdog](docs/en/utah-watchdog.md) · [中文](docs/zh/utah-claw-studio.md)

## Firmware (current state)

`firmware/src/main.cpp` is the entire firmware: a non-blocking 7.83 Hz 50%-duty square wave on Port B (G8), START/STOP over USB serial, touch-to-toggle, on-screen status, and 1 Hz JSON telemetry. The "Omega defense stack" / "Sovereign edge tier" / "Reality substrate" modules described in earlier releases (v0.8.2–v0.8.4) were unused dead code — never referenced by `platformio.ini` or linked into a build — and have been deleted. Their doc pages are kept for historical reference only, each marked with a removal notice: [docs/en/omega-defense-stack.md](docs/en/omega-defense-stack.md), [docs/en/sovereign-edge-tier.md](docs/en/sovereign-edge-tier.md), [docs/en/reality-substrate.md](docs/en/reality-substrate.md).

## One-time firmware flash (adult helper)

An adult only needs to flash firmware **once**:

```powershell
cd firmware
.\flash-cores3.ps1
```

Or manually:

```text
cd firmware
py -m platformio run -e m5stack-cores3 -t upload
```

After that, children use only Utah Flux Studio.

## Developer tooling

| Tool | Purpose |
|------|---------|
| `pytest tests/` | Host contract + validation suite (159+ tests) |
| `utah-flux-omniscient` | Auto-scan CoreS3 + live discovery deck (`:8000`) |
| `utah-claw-studio` | Local Ollama vibe-coding + auto-heal (`:8024`) |
| `enable_dashboard=True` | Live terminal system matrix from health vitals |
| `enable_secure_wire=True` (default) | Anti-replay wrapping on `send_fastpath()` |
| `make quality` | Lint / type checks (optional) |

## Project files

- Save: **Save Project** → `.flux.json` file
- Open: **Open Project** → pick your file
- Starters: built-in templates (Hello, Tilt Alarm, Party Mode)

## Repository layout

| Folder | Purpose |
|--------|---------|
| `host/utah_flux/` | Utah-Flux visual library + Studio server |
| `host/m5resolver/` | Intent engine, typestate, secure wire, agent |
| `firmware/` | Dual-core device runtime |
| `registry/` | Hardware unit catalog |
| `android/` | Mesh participant + USB fast-path bridge |
| `projects/` | Example `.flux.json` projects |
| `launch/` | Double-click launchers (Flux, UtahClaw, Omniscient, Watchdog, Forge) |
| `.sovereign/` | Sovereign operator pack (guides + examples) — see [sovereign-operator-pack.md](docs/en/sovereign-operator-pack.md) |
| `Install UtahClaw.bat` | One-time UtahClaw + Ollama deps |
| `adr/` | Architecture decision records |
| `docs/` | Guides (English / 中文) |

## Documentation

| Language | Index |
|----------|--------|
| English | [docs/en/README.md](docs/en/README.md) |
| 中文 | [docs/zh/README.md](docs/zh/README.md) |

Tutorials for children, teachers, developers, engineers, and M5Stack staff are in `docs/*/tutorials/`.

## License

MIT — see `LICENSE`.
