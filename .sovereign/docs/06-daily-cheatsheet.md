# Daily Cheatsheet — Stick This on Your Monitor

---

## Morning startup (2 minutes)

```text
1. ollama run llama3          ← leave terminal open
2. Double-click Start Ghost Forge.bat
3. Plug CoreS3 USB
4. Rescan → pick COM port
```

---

## Deploy a secret recipe

```text
Load .flux.json → examples/your_file.flux.json
INJECT MANIFEST & ARM AGENT
Watch right panel for ack ok:true
```

---

## Deploy pasted JSON (skip compile)

Paste intent JSON in left box → INJECT.

---

## Copy recipe from UtahClaw (public tool)

```text
launch/Start UtahClaw Studio.bat
Vibe-code in browser → copy deployed JSON
Paste into Ghost Forge left panel → INJECT
```

---

## Useful terminal commands

| Command | Why |
|---------|-----|
| `git status` | Make sure secrets aren't staged |
| `py -m pytest tests/ -q` | Check public code still healthy |
| `ollama list` | See downloaded brains |
| `ollama pull llama3` | Download/update ghost brain |
| `py -m serial.tools.list_ports` | List COM ports |

---

## File places (where to put things)

| Put inventions here | NOT here |
|---------------------|----------|
| `.sovereign/examples/` | `projects/` (public) |
| Private notes in `.sovereign/docs/` | GitHub issues with secrets |

---

## Status words in Ghost Forge

| Status label | Meaning |
|--------------|---------|
| `[AGENT: IDLE · AIR-GAPPED]` | Ready, no deploy yet |
| `[AGENT: MONITORING ENTHALPY]` | Deployed, watching serial |
| `[AGENT: SELF-HEALING]` | Ghost fixing an error |
| `[AGENT: NEEDS HUMAN]` | 3 heals failed — you take over |
| `[AGENT: OFFLINE]` | Serial or connection broke |

---

## Before `git push` (always)

```text
git status
```

Must NOT list: `ghost_forge.py`, `.sovereign/`

---

## One-liner compile test

```text
py -c "import json,sys; sys.path.insert(0,'host'); from utah_flux.compiler import compile_project; from utah_flux.project import FluxProject; print(compile_project(FluxProject.from_dict(json.load(open('.sovereign/examples/somatic_metronome.flux.json'))))['ok'])"
```

Should print `True`.

---

**Full story:** [README.md](../README.md)
