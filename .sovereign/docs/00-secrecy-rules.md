# Secrecy Rules — Read First

**General 23 — read this before your first `git push`.**

---

## Golden rule

> **`ghost_forge.py` and `.sovereign/Start Ghost Forge.bat` never go to GitHub.**

The **operator pack** (guides + example blueprints) **can** be public — see below.

---

## Never commit

| Item | Why |
|------|-----|
| `ghost_forge.py` | Full Ghost Forge with wire bindings + Ollama auto-heal |
| `.sovereign/Start Ghost Forge.bat` | Local-only launcher |
| Personal secret inventions you are not ready to share | IP protection |
| API keys, `.env`, credentials | Security |

---

## Safe to commit (operator pack)

| Item | Purpose |
|------|---------|
| `.sovereign/README.md` | Index |
| `.sovereign/docs/` | Teaching guides |
| `.sovereign/examples/` | Sample blueprints (Sanctum, Somatic Metronome) |

`.gitignore` blocks everything else under `.sovereign/` by default.

---

## Before every `git push`

```text
git status
```

### Safe

- Public docs, `host/`, `firmware/`, tracked `.sovereign/docs/` and `examples/`
- **No** `ghost_forge.py`

### Stop

```text
new file: ghost_forge.py
new file: .sovereign/Start Ghost Forge.bat
```

Fix: `git restore --staged <file>` — never `git add -f` on secrets.

---

## Where to keep inventions

| Private | Public |
|---------|--------|
| `.sovereign/examples/my_secret.flux.json` | `projects/hello.flux.json` when ready |
| Local Ghost Forge session | Utah Watchdog for quick tests |

---

## Cloud AI warning

Do not paste private intent JSON into public chatbots. Use **Ollama locally** or Ghost Forge self-heal.

---

## Backup

Copy `.sovereign/` to encrypted USB or home NAS — not public GitHub.

---

**Next:** [01-start-here-like-a-child.md](01-start-here-like-a-child.md)
