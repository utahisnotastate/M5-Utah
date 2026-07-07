# 👻 Ghost Forge — Start Here (Like You're 8 Years Old)

**General 23, this folder is YOUR SECRET LAB.**  
It never goes to GitHub. It never phones home. It lives only on your computer.

---

## What is the Ghost Forge?

Imagine you have a **magic workshop** in your bedroom.

- The **M5Stack** is a little robot box with a screen.
- The **Ghost Forge** is a window on your computer where you paste a recipe (a `.flux.json` file).
- You press a big button, and the recipe flies through the USB cable into the robot.
- If the robot gets confused and yells **"Error!"**, a **ghost helper** (Llama-3 on YOUR PC) fixes the recipe and tries again.

**No internet required.** The ghost lives inside your computer, not in the cloud.

---

## Step 1: One-time setup (ask a grown-up once)

1. Install Python if you don't have it.
2. Open a terminal in the `m5-utah` folder and run:
   ```text
   pip install -e host
   pip install pyserial requests
   ```
3. Install **Ollama** from https://ollama.com (this is your local ghost brain).
4. In another terminal, run:
   ```text
   ollama run llama3
   ```
   Wait until it says it's ready. **Leave that window open.**

5. Flash the M5Stack firmware **once** (grown-up job):
   ```text
   cd firmware
   py -m platformio run -e m5stack-cores3 -t upload
   ```

---

## Step 2: Open the Ghost Forge

Double-click:

```text
.sovereign/Start Ghost Forge.bat
```

Or from the repo folder:

```text
python ghost_forge.py
```

You should see a **black window** with green text. That means the forge is awake.

---

## Step 3: Try the Somatic Metronome

1. Click **Load .flux.json**
2. Pick: `.sovereign/examples/somatic_metronome.flux.json`
3. Plug your M5Stack CoreS3 into USB
4. Pick your COM port at the top (look for ESP32 / M5Stack)
5. Click **[ INJECT MANIFEST & ARM AGENT ]**

Watch the right side — that's the robot talking back to you!

---

## What the buttons mean

| Thing | What it does |
|-------|----------------|
| **Load .flux.json** | Opens a recipe file from your secret examples folder |
| **Rescan** | Looks for USB ports again |
| **Left box** | The recipe / blueprint you want the robot to run |
| **Right box** | Everything the robot says back (like a walkie-talkie log) |
| **INJECT MANIFEST** | Sends the recipe to the robot AND turns on the ghost helper |
| **Ollama model** | Which local brain to use (usually `llama3`) |

---

## The self-healing magic loop

```
You paste recipe
      ↓
Forge sends it to M5Stack
      ↓
Robot runs it
      ↓
Error? → Ghost reads error → fixes recipe → sends again
      ↓
Success! 🎉
```

All of this happens **on your desk**. No data leaves your house.

---

## Rules for General 23

1. **Never** put `ghost_forge.py` or `.sovereign/` on GitHub — `.gitignore` blocks them.
2. **Never** paste secret schematics into ChatGPT or cloud IDEs.
3. **Always** keep Ollama running locally when you want the ghost to help.
4. If the ghost can't connect, run `ollama run llama3` again.

---

## Next adventures

| Read this | When |
|-----------|------|
| [04-all-private-features.md](04-all-private-features.md) | "What does everything do?" |
| [05-debugging-detective.md](05-debugging-detective.md) | Something broke — debug step by step |
| [06-daily-cheatsheet.md](06-daily-cheatsheet.md) | Quick commands every day |
| [07-ghost-brain-ollama.md](07-ghost-brain-ollama.md) | Ollama / local AI help |
| [02-make-your-own-blueprint.md](02-make-your-own-blueprint.md) | Invent new recipes |
| [03-troubleshooting.md](03-troubleshooting.md) | Emergency fixes |
| [08-glossary.md](08-glossary.md) | Word meanings |

**Master index:** [../README.md](../README.md)
