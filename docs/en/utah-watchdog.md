# Utah Watchdog (Sovereign Auto-Deployer)

**Zero-click deploy:** save a `.flux.json` file in `projects/` and the Watchdog streams the compiled intent to your M5Stack over USB.

## Quick start

1. One-time: `pip install -e host` and `pip install pyserial watchdog`
2. Flash firmware once: `firmware\flash-cores3.ps1`
3. Double-click **`Start Utah Watchdog.bat`**
4. Edit or copy a project into `projects/` — e.g. `hello.flux.json`
5. Console shows: `[UTAH-WATCHDOG] Streamed ...` and hardware ACK

## How it works

```
projects/*.flux.json  →  file change detected
       →  compile (utah_flux.compiler if bricks/links)
       →  JSON line over serial (115200)
       →  M5Kernel intent pipeline  →  ACK
```

The Watchdog uses the same intent contract as Utah Flux Studio and Ghost Forge, but without opening a browser or GUI.

## Requirements

| Item | Notes |
|------|-------|
| Python 3.10+ | `py utah_watchdog.py` |
| `watchdog` package | File system events |
| `pyserial` | USB link |
| M5Stack USB | One open serial client only |

## COM port rules

Close before starting Watchdog:

- UtahClaw daemon
- Ghost Forge / Utah Forge
- PlatformIO monitor
- Arduino serial plotter

## Troubleshooting

| Symptom | Fix |
|---------|-----|
| `No devices found` | Plug USB; check Device Manager COM port |
| `Topology Error` | Fix bricks/links in `.flux.json` |
| `Syntax Fracture` | Validate JSON |
| No ACK | Reflash firmware; confirm baud 115200 |

## Related

- [Sovereign operator pack](../../.sovereign/README.md)
- [Field graph compiler](field-graph-compiler.md) — for `nodes`/`bindings` use Ghost Forge or compile via `field_compiler.py` first
- [Operations runbook](operations-runbook.md)
