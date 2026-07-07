# Word Glossary (Kid-Friendly)

Hard words translated for General 23.

---

| Word | Means |
|------|--------|
| **Intent** | Instructions for the robot, usually JSON |
| **`.flux.json`** | Lego-style recipe file (bricks + links) |
| **Compile** | Turn `.flux.json` into intent JSON the chip understands |
| **Manifest** | Your recipe / blueprint — what you want to happen |
| **Inject** | Send data through USB cable to M5Stack |
| **Serial / COM port** | The USB doorway between PC and robot (like `COM7`) |
| **Baud rate** | Serial speed — we use `115200` |
| **Telemetry** | Robot talking back — text in the right panel |
| **Ollama** | App that runs AI on your PC only |
| **Ghost / Agent** | The local AI that fixes errors |
| **Self-heal** | Ghost sees error → writes fix → tries again |
| **Air-gapped** | Not connected to internet for secrets |
| **Sovereign** | You own it — not the cloud |
| **Immortal Bootloader** | Firmware flashed once; then recipes update behavior |
| **I2C** | Wire protocol for Grove sensors on Port A |
| **ACK** | Robot saying "I got it" (`ok: true`) |
| **Traceback** | Python-style error stack — ghost food |
| **`.gitignore`** | List of files Git must never upload |
| **GitHub** | Public website for code — we hide secrets from it |
| **CoreS3** | Your M5Stack brain board (ESP32-S3) |
| **Grove Port A** | Where sensors plug in on the side |

---

## Scary messages decoded

| Message | Don't panic — it means |
|---------|------------------------|
| `LINK SEVERED` | Forge lost WebSocket or serial — restart forge |
| `Ollama not running` | Open `ollama run llama3` |
| `NEEDS HUMAN` | Ghost tried 3 fixes — your turn |
| `COMPILE` warning | Recipe JSON shape wrong |
| `[IMMORTAL]` | Discovery scan working — good! |
| `security_signature_rejected` | Intent needs crypto signing (advanced) |

---

**Home:** [../README.md](../README.md)
