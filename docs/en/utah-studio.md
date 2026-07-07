# Utah Studio (unified GUI)

One browser app for the full m5-utah workflow — **no command line**.

## Start

1. Run **`Install Utah Studio.bat`** once.
2. Double-click **`Start Utah Studio.bat`**.
3. Browser opens at **http://127.0.0.1:8780**.

## Panels

| Panel | Replaces |
|-------|----------|
| Dashboard | Status from all former tools |
| Build | Utah Flux Studio (Lego IDE) |
| Flash firmware | `firmware/flash-cores3.ps1` |
| Deploy | Manual push from `projects/` |
| Vibe (Ollama) | UtahClaw intent canvas |
| Discovery | Omniscient deck |
| Watchdog | `Start Utah Watchdog.bat` |

## First-time hardware

1. Plug in M5Stack CoreS3 (USB, VID `303A`).
2. Open **Flash firmware** → **Flash CoreS3 now**.
3. If upload fails: hold **LEFT** button, tap **RESET**, release, flash again.
4. **Connect device** on the dashboard.
5. Use **Build** or **Deploy** to send intents.

## Design

Material Dashboard–inspired **light theme** (white cards, `#f0f2f5` background, indigo accent `#5e72e4`) — see Creative Tim MD2 patterns in the operator knowledge base.

## Technical

- Server: `host/utah_flux/unified_studio.py`
- Static UI: `host/utah_flux/static/unified/`
- Entry point: `utah-studio` (`pip install -e "host[studio]"`)

Legacy ports (8765, 8024, 8000) remain for compatibility; Utah Studio is the recommended path.
