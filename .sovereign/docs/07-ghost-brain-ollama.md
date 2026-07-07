# Your Ghost Brain (Ollama) — Explained Simply

The **ghost** is not magic. It's a **big file on your hard drive** that answers questions — like a very smart parrot that never leaves your house.

---

## What is Ollama?

**Ollama** is an app that runs AI models **locally**.

- Download once
- Runs on `127.0.0.1` (which means "this computer only")
- No account required for basic use
- No sending your recipes to OpenAI

Ghost Forge talks to Ollama. Ollama never talks to the cloud **during** a fix (after initial model download).

---

## Install (one time)

1. Go to https://ollama.com  
2. Download for Windows/Mac/Linux  
3. Install like any app  

---

## Download the brain (one time)

```text
ollama pull llama3
```

This downloads gigabytes to your PC. **Use WiFi once.** After that, airplane mode still works.

---

## Wake the brain (every session)

```text
ollama run llama3
```

You'll see a prompt. **Leave this window open** while using Ghost Forge self-heal.

You can also run Ollama as a background service — the app usually does this automatically after install.

---

## How Ghost Forge talks to it

Ghost Forge sends HTTP POST to:

```text
http://127.0.0.1:11434/api/generate
```

With a prompt like:

> "The M5Stack payload failed. Here's the error. Output ONLY fixed JSON."

Ollama responds with text. Forge pastes it in the left panel and re-injects.

**Your recipe and error text never leave `127.0.0.1`.**

---

## Test if the brain is alive

**Windows PowerShell:**

```text
curl http://127.0.0.1:11434/api/tags
```

**Or:**

```text
ollama list
```

If you see `llama3` in the list → good.

---

## Picking a model

In Ghost Forge bottom-left, type model name:

| Model | Good for |
|-------|----------|
| `llama3` | Default — balanced |
| `mistral` | Sometimes shorter fixes |
| `llama3.2` | Newer (if you pulled it) |

Change model → pull it first: `ollama pull mistral`

---

## When the ghost says dumb things

Local models aren't perfect. If the fix is wrong:

1. Don't deploy blindly — read the left panel JSON  
2. Edit manually  
3. Try again  
4. Or fix the `.flux.json` yourself using `02-make-your-own-blueprint.md`

---

## RAM requirements (grown-up note)

- 8 GB RAM = tight, may be slow  
- 16 GB RAM = comfortable for llama3  
- Close Chrome tabs if healing is slow  

---

## Air-gap promise checklist

- [ ] Ollama running  
- [ ] `curl 127.0.0.1:11434` works  
- [ ] WiFi can be OFF after models downloaded  
- [ ] Ghost Forge status says AIR-GAPPED  

---

**Back:** [README.md](../README.md) · **Broken?** [05-debugging-detective.md](05-debugging-detective.md)
