# Every Private Feature Explained (Like You're 8)

This page tells you **what each secret tool does** and **when to use it**.

---

## 1. `ghost_forge.py` — The Ghost Forge

**What it is:** A black window on your computer (made with `tkinter` — built into Python).

**What it does:**
1. You paste a recipe (`.flux.json`) or intent JSON on the **left**
2. It **compiles** `.flux.json` into robot language automatically
3. It sends that through the **USB cable** to your M5Stack
4. It **listens** to everything the robot says on the **right**
5. If the robot reports an **error**, it asks **Ollama** (local ghost) to fix the recipe and tries again (up to 3 times)

**When to use it:**  
When you want **deploy + auto-debug** in one tool, fully offline.

**When NOT to use it:**  
When you're just playing with Lego bricks in Utah Flux Studio (that's the kid-friendly public IDE).

---

## 2. Left panel — "Input Manifest"

**What goes here:**
- A `.flux.json` blueprint (Lego recipe), OR
- Raw intent JSON (advanced — robot language already compiled)

**Magic trick:** If you paste `.flux.json`, the forge rewrites the left box into intent JSON after you click INJECT (or when compile runs).

---

## 3. Right panel — "Silicon Telemetry"

**What goes here:**  
Everything the M5Stack prints over USB — boot messages, errors, discovery events, ACKs.

**How to read it:**
- Green-ish normal text = robot is alive and talking
- Lines with `Traceback`, `Error`, `Exception` = robot is confused (ghost will try to help)
- `[FORGE]` lines = the forge telling you what *it* did

**Detective tip:** Always read the **last 10 lines** first when something breaks.

---

## 4. **[ INJECT MANIFEST & ARM AGENT ]** button

**What happens when you click:**

```
Click button
    → Pick serial port
    → Compile .flux.json (if needed)
    → Open USB at 115200 baud
    → Send JSON intent + newline to robot
    → Start watchdog loop (watches for errors forever until you close)
```

**"ARM AGENT"** means: turn on the self-healing ghost. It watches for errors after deploy.

---

## 5. **Load .flux.json** button

Opens a file picker. Default folder: `.sovereign/examples/`

Use this to load secret blueprints without copy-pasting.

---

## 6. **Rescan** button

USB ports change when you unplug/plug devices. Rescan refreshes the COM port dropdown.

**Prefer ports that smell like ESP32:** The forge tries to put M5Stack/Espressif ports first.

---

## 7. **Ollama model** box

Usually type: `llama3`

This tells the ghost **which brain file** on your hard drive to use.  
The forge only talks to `http://127.0.0.1:11434` — your machine, not the cloud.

Other models you can try locally: `mistral`, `llama3.2` (if you downloaded them with `ollama pull`).

---

## 8. `.sovereign/examples/` — Secret recipe drawer

**What it is:** A folder for blueprints that never go to GitHub.

**Included example:**
- `somatic_metronome.flux.json` — calm "Breathe" screen + soft beep demo

**Your job:** Put your own inventions here. Name them `my_cool_idea.flux.json`.

---

## 9. `Start Ghost Forge.bat` — The easy button

Double-click from File Explorer. It runs `python ghost_forge.py` from the repo root.

Keep the black forge window open while you work.

---

## 10. The self-healing loop (private superpower)

```
                    ┌─────────────────┐
                    │  You click      │
                    │  INJECT         │
                    └────────┬────────┘
                             ▼
                    ┌─────────────────┐
                    │  M5Stack runs   │
                    │  your intent    │
                    └────────┬────────┘
                             │
              ┌──────────────┴──────────────┐
              ▼                             ▼
         ✅ Success                    ❌ Error line
         (happy robot)                      │
                                            ▼
                                   ┌─────────────────┐
                                   │ Ollama on YOUR  │
                                   │ PC fixes recipe │
                                   └────────┬────────┘
                                            ▼
                                   ┌─────────────────┐
                                   │ Re-inject       │
                                   │ (max 3 tries)   │
                                   └─────────────────┘
```

**Important:** The ghost only sees what appears in the **right panel** error text + your **left panel** recipe. It does not send anything to the internet.

---

## 11. `.gitignore` — Your invisibility cloak

These lines protect you:

```gitignore
ghost_forge.py
.sovereign/
```

GitHub will never receive these files **if you don't force-add them**.

---

## 12. Cousin tools (public, but work together)

These live in the normal repo and **can** be on GitHub. They complement your private forge:

| Tool | Port | Private? | Use for |
|------|------|----------|---------|
| Utah Flux Studio | 8765 | Public | Lego brick IDE for kids |
| Omniscient deck | 8000 | Public | Watch sensors auto-appear |
| UtahClaw canvas | 8024 | Public | Type English → vibe-code in browser |

**Workflow idea:** Vibe-code in UtahClaw (public) → copy JSON → paste into Ghost Forge (private) → deploy with self-heal.

---

## 13. What the forge does NOT do

- ❌ Does not upload to cloud  
- ❌ Does not flash new firmware every time (flash once!)  
- ❌ Does not fix hardware unplugged / wrong cable  
- ❌ Does not work without Ollama running (for self-heal)  
- ❌ Does not push to GitHub (that's your job to avoid)

---

**Next:** [05-debugging-detective.md](05-debugging-detective.md) — learn to debug like a pro kid detective.
