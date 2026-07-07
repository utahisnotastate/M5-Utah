# Troubleshooting the Ghost Forge

---

## "No target silicon detected"

- Plug USB-C **data** cable (not charge-only)
- Click **Rescan**
- On Windows: check Device Manager → Ports (COM & LPT)
- Try a different USB port

---

## "Ollama not running"

The ghost brain is asleep. Wake it:

```text
ollama run llama3
```

Keep that terminal open. The forge only talks to `127.0.0.1:11434` on **your** machine.

---

## Right panel silent after inject

- Confirm firmware was flashed once (Immortal Bootloader)
- Baud rate is 115200 (default)
- Press reset button on CoreS3
- Try sending again

---

## Progress bar — when is install done?

Ghost Forge now shows **Phase** + **%** above the log panel:

| Phase | Meaning |
|-------|---------|
| CONNECTING | Opening COM port |
| BOOT WAIT | Waiting for kernel after USB reset |
| UPLOADING | Sending manifest (M5 screen shows **RECEIVING MANIFEST**) |
| WAITING FOR ACK | Payload sent — waiting for `{"type":"ack","ok":true}` |
| **INSTALL COMPLETE** | Done — safe to use the app |
| **LIVE** | Field-graph file with IMU bindings — move device to update UI |

**You are done when:** phase reads **INSTALL COMPLETE** (or **LIVE** for sanctum-style files) and the log says `✓ Install complete`.

---

## Complex `.flux.json` (nodes / bindings / sanctum)

Two blueprint formats exist:

| Format | Keys | Example |
|--------|------|---------|
| **Brick** (Lego) | `bricks`, `links` | `somatic_metronome.flux.json` |
| **Field graph** | `nodes`, `bindings`, `layout` | `sanctum.flux.json` |

Field-graph files compile to multi-element display + reactive IMU bindings. Ghost Forge keeps **LIVE** after ACK and pushes display updates when you move the device.

**Requires current firmware** (reflash once if sanctum screen stays blank):
```text
cd firmware
.\flash-cores3.ps1
```

Load `examples/sanctum.flux.json` from `.sovereign/examples/` to test.

---

Your `.flux.json` has a typo. Common fixes:

- Every brick needs `"id"` and `"type"`
- `"wires"` must list `{ "from": "...", "to": "..." }` with real brick ids
- Use double quotes `"` not single quotes `'`

---

## Agent keeps failing after 3 heals

The ghost tried three times. Time for human eyes:

1. Copy the **right panel** error text
2. Read the left panel JSON — is it valid? (paste into jsonlint.com **offline tool** or Python)
3. Re-flash firmware if the device feels "stuck"

---

## "Did any of this go to the cloud?"

**No** — if you followed the rules:

- Ghost Forge → serial USB only
- Ollama → localhost only
- `.sovereign/` and `ghost_forge.py` → `.gitignore` → never on GitHub

To double-check before any public `git push`:

```text
git status
```

You should **NOT** see `ghost_forge.py` or `.sovereign/` in the list.

---

## `stack overflow in task speculative_sha` (boot loop)

**What it means:** The firmware heartbeat sandbox task ran out of stack while drawing to the screen. The device reboots forever and **never accepts intents**.

**Fix (required):**
```text
cd firmware
.\flash-cores3.ps1
```
Or: `py -m platformio run -e m5stack-cores3 -t upload --upload-port COM4`

If esptool says **No serial data received**, the old firmware is crash-looping — hold **LEFT button**, tap **RESET**, release, upload again within 10s.

Firmware increases sandbox stack to 8KB and uses a no-display boot heartbeat so **M5 Resolver Online** stays steady (not reboot-blinking).

**After reflash:** Wait until right panel shows `[CORE 1]` and `[PIPE]` lines **without** panic between them, then INJECT.

**Do not** let Ghost Forge auto-heal this — it is a firmware bug, not a bad JSON recipe.

---

## Left panel JSON sent but screen doesn't change

**Symptoms:** CoreS3 shows blinking `M5 Resolver Online` forever.

**Causes & fixes:**

1. **Firmware not flashed with current m5-utah** (most common)
   ```text
   pip install platformio
   cd firmware
   py -m platformio run -e m5stack-cores3 -t upload
   ```
   `No module named platformio` → run `pip install platformio` in your venv first.

2. **USB open resets the board** — Ghost Forge now waits for `[M5-KERNEL]` boot lines before inject. Watch the right panel for boot banners, then `Device ACK`.

3. **Wrong COM port** — Rescan; pick Espressif/M5Stack port.

4. **Recipe missing `when_start`** — `.flux.json` must wire actions to a `when_start` trigger via `links`.

5. **Look for ACK in right panel:**
   - `{"type":"ack","ok":true}` = success (screen should show your text)
   - `{"type":"ack","ok":false,...}` = rejected — read the error field
   - `security_signature_rejected` = rare for display-only intents

6. **Quick test intent** (paste in left panel, INJECT):
   ```json
   {"display":{"clear":true,"text":{"x":8,"y":40,"size":2,"color":65535,"payload":"Hello"}}}
   ```

---

## Emergency reset

1. Close Ghost Forge
2. Unplug CoreS3
3. Run `ollama run llama3` again
4. Plug in, reopen forge, rescan, retry

You've got this, General 23.

**More help:** [05-debugging-detective.md](05-debugging-detective.md) · [07-ghost-brain-ollama.md](07-ghost-brain-ollama.md) · [../README.md](../README.md)
