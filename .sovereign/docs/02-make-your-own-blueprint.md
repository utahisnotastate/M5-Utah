# Make Your Own Blueprint (.flux.json)

This is how you tell the robot what to do **without writing C++**.

---

## A blueprint is a Lego instruction sheet

Your `.flux.json` file has:

- **bricks** — little actions (show text, play a beep, blink LED)
- **wires** — which brick runs after which (like connecting Lego studs)

Example shape:

```json
{
  "name": "My Cool Project",
  "bricks": [
    { "id": "b1", "type": "show_message", "params": { "text": "Hi!", "color": "green" } }
  ],
  "wires": []
}
```

Save it anywhere in `.sovereign/examples/` with a name like `my_project.flux.json`.

---

## Brick types you can use today

| Brick type | What the robot does |
|------------|---------------------|
| `show_message` | Writes words on the screen |
| `play_sound` | Beeps (pitch: low / medium / high) |
| `happy_blink` | Green "YAY!" + happy beep |
| `alert_alarm` | Red warning + alert tone |

---

## Workflow with Ghost Forge

1. Write or copy a `.flux.json` into `.sovereign/examples/`
2. Open Ghost Forge
3. **Load .flux.json** → pick your file
4. The forge **compiles** it into robot language automatically (left box updates)
5. **INJECT MANIFEST**

You never touch PlatformIO again for day-to-day changes — **flash once, vibe forever**.

---

## Somatic Metronome idea

The included `somatic_metronome.flux.json` is a calm demo:

- Shows "Breathe" on screen
- Plays a soft low beep

Use it to test that your whole loop works before building bigger inventions.

---

## Tip for General 23

If you want the ghost to write a blueprint from English, use **UtahClaw Studio** (`launch/Start UtahClaw Studio.bat`) to vibe-code, then copy the result into Ghost Forge for deploy-with-healing.

Both tools stay **offline**. Both stay **off GitHub**.
