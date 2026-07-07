# Debugging Like a Detective 🕵️

When something breaks, don't panic. **Detectives ask questions in order.**

---

## The 5 detective questions

Ask these **every time**, in order:

### 1. "Is the ghost brain awake?"

Open a terminal:

```text
ollama run llama3
```

If this window is closed, self-healing won't work (deploy still might).

**Test the brain:**

```text
curl http://127.0.0.1:11434/api/tags
```

You should see JSON listing models. If connection refused → start Ollama.

---

### 2. "Is the robot plugged in?"

- USB-C **data** cable (not charge-only)
- CoreS3 power LED on
- Click **Rescan** in Ghost Forge
- Windows: Device Manager → Ports (COM & LPT)

**Clue:** Port list empty = cable or driver issue, not recipe issue.

---

### 3. "Did we flash firmware once?"

Private tools assume **Immortal Bootloader** firmware is on the chip.

Grown-up one-time command:

```text
cd firmware
py -m platformio run -e m5stack-cores3 -t upload
```

**Clue:** Total silence on right panel after inject + no boot messages = maybe no firmware.

---

### 4. "Is the recipe valid?"

**Left panel checks:**

- `.flux.json` must have `bricks` and `links` (not `wires` alone — forge converts `wires` too)
- Every action needs a trigger like `when_start` wired with `links`

**Quick test in terminal:**

```text
cd m5-utah
py -c "import json,sys; sys.path.insert(0,'host'); from utah_flux.compiler import compile_project; from utah_flux.project import FluxProject; d=json.load(open('.sovereign/examples/somatic_metronome.flux.json')); r=compile_project(FluxProject.from_dict(d)); print('OK' if r['ok'] else r['errors'])"
```

Should print `OK`.

---

### 5. "What did the robot actually say?"

Scroll the **right panel**. Copy the last 20 lines into a notepad.

Look for:

| Text you see | Meaning |
|--------------|---------|
| `[IMMORTAL]` | I2C discovery running — good sign |
| `[M5-KERNEL]` | Dual-core kernel online — good |
| `{"type":"ack","ok":true}` | Robot accepted your intent — success! |
| `Traceback` / `SyntaxError` | Code/recipe problem — ghost should help |
| `security` / `signature` | Intent security rejected — see below |
| Garbled symbols | Wrong baud (should be 115200) or bad cable |

---

## Debug modes (what to try)

### Mode A: "Just listen" (no inject)

1. Close Ghost Forge
2. Open serial monitor: `py -m serial.tools.miniterm COM7 115200` (replace COM7)
3. Press reset on CoreS3
4. You should see boot banners scroll by

If nothing prints → hardware/cable/firmware, not forge.

---

### Mode B: "Manual inject" (no ghost)

1. Paste **compiled JSON** intent in left panel (after loading .flux.json once)
2. Make sure Ollama is **optional** for this test
3. INJECT and watch for `ack`

If manual JSON works but `.flux.json` fails → compile problem. Check `links` and `when_start`.

---

### Mode C: "Full ghost loop"

1. Ollama running
2. Intentionally broken JSON (advanced) OR wait for real error
3. Watch agent panel for `[AGENT] Entropy detected`
4. Should see patch + re-inject

If agent says `Ollama not running` → Mode A for Ollama first.

---

## Common bugs and fixes

### "No target silicon detected"

→ Rescan, replug USB, try different port.

### "[COMPILE] ..." warnings in log

→ Fix `.flux.json` structure. Read `02-make-your-own-blueprint.md`.

### Agent loops 3 times then gives up

→ Error too hard for local model, or Ollama returning garbage.  
→ Copy error + recipe. Fix manually in left panel.  
→ Try `mistral` model if `llama3` struggles.

### Left panel JSON sent but screen doesn't change

→ Intent might be valid but minimal (e.g. only registry).  
→ Try `show_message` brick with `when_start` link.  
→ Check right panel for `ack` — `ok: false` means robot rejected it.

### `security_signature_rejected` in telemetry

→ Robot wants signed intents in secure mode.  
→ For private testing, use simple display/speaker intents from compiler.  
→ Advanced: learn `m5resolver.security.sign_intent` (public docs).

---

## The detective's notebook

Keep a file on your desktop: `forge_debug_log.txt`

Every session write:

```text
DATE:
COM PORT:
RECIPE FILE:
LAST 10 LINES OF RIGHT PANEL:
DID GHOST HEAL? yes/no
WHAT FIXED IT:
```

Patterns emerge after 3 sessions. You'll feel like a wizard.

---

## When to ask a grown-up

- Smoke smell (seriously)
- PC doesn't see COM port at all after 3 cables
- `platformio upload` fails every time
- You accidentally ran `git add -f ghost_forge.py` (force add)

---

## Emergency reset dance

1. Close Ghost Forge  
2. Unplug CoreS3 10 seconds  
3. `ollama run llama3`  
4. Plug in, Rescan, reload somatic metronome, INJECT  

Works more often than you'd think.

---

**Back to:** [README.md](../README.md) · **Emergency:** [03-troubleshooting.md](03-troubleshooting.md)
