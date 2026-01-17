# Deckly - Stream Deck Style Launcher

## Overview

Deckly is a Python Qt application that provides a configurable, Stream Deck-style button interface. Users can define buttons via a JSON configuration file, each with a custom icon and an associated action (running an external process).

---

## Goals

- Simple, grid-based button UI resembling a Stream Deck
- JSON-driven configuration for easy customization
- Each button displays an icon and triggers a process on click
- Lightweight and easy to extend

---

## Tech Stack

| Component       | Technology       |
|-----------------|------------------|
| Language        | Python 3.10+     |
| UI Framework    | PyQt6            |
| Configuration   | JSON             |

---

## Configuration Schema

The app reads a `config.json` file from the application directory to define the button grid.

**If `config.json` is missing or invalid**, the app displays a modal dialog informing the user and showing the expected file path, then exits.

```json
{
  "grid": {
    "rows": 2,
    "columns": 3
  },
  "buttons": [
    {
      "row": 0,
      "column": 0,
      "label": "Button 1",
      "icon": "icons/icon1.png",
      "cmd": "python",
      "params": ["scripts/hello_world.py", "1"]
    },
    {
      "row": 0,
      "column": 1,
      "label": "Button 2",
      "icon": "icons/icon2.png",
      "cmd": "python",
      "params": ["scripts/hello_world.py", "2"]
    },
    {
      "row": 1,
      "column": 2,
      "label": "Notepad",
      "icon": "icons/notepad.png",
      "cmd": "C:\\Windows\\System32\\notepad.exe",
      "params": []
    }
  ]
}
```

### Field Descriptions

| Field              | Type     | Description                                                    |
|--------------------|----------|----------------------------------------------------------------|
| `grid.rows`        | int      | Number of rows in the button grid                              |
| `grid.columns`     | int      | Number of columns in the button grid                           |
| `buttons`          | array    | List of button definitions                                     |
| `buttons[].row`    | int      | Row position (0-indexed)                                       |
| `buttons[].column` | int      | Column position (0-indexed)                                    |
| `buttons[].label`  | string   | Display label (shown below icon, Stream Deck style)            |
| `buttons[].icon`   | string   | Path to PNG icon (relative to app root, or absolute)           |
| `buttons[].cmd`    | string   | Command to execute (relative or fully qualified path)          |
| `buttons[].params` | array    | Array of string parameters to pass to the command              |

### Working Directory

- Commands run with the **application directory** as the working directory
- Supports both relative paths (e.g., `python`) and fully qualified paths (e.g., `C:\Windows\System32\notepad.exe`)

---

## UI Specification

### Layout

```
┌─────────────────────────────────────┐
│              Deckly                 │
├───────────┬───────────┬─────────────┤
│   [Icon]  │   [Icon]  │    [?]      │
│  Button 1 │  Button 2 │   (empty)   │
├───────────┼───────────┼─────────────┤
│    [?]    │    [?]    │   [Icon]    │
│  (empty)  │  (empty)  │  Notepad    │
└───────────┴───────────┴─────────────┘
```

### Button Specifications

| Property          | Value                                                      |
|-------------------|------------------------------------------------------------|
| Size              | Dynamic based on screen resolution (see below)             |
| Icon position     | Centered in upper portion of button                        |
| Label position    | Below icon, inside button (Stream Deck style)              |
| Icon format       | PNG                                                        |

### Dynamic Button Sizing

Button size scales based on **primary monitor resolution**:

| Screen Height | Button Size | Rationale                    |
|---------------|-------------|------------------------------|
| ≤ 720p        | 60×60 px    | Small screens, compact UI    |
| 1080p         | 80×80 px    | Reference size               |
| 1440p         | 100×100 px  | Larger screens               |
| 4K (2160p)    | 120×120 px  | High-res displays            |

**Formula**: `button_size = base_size * (screen_height / 1080)` with min 60px, max 120px

### Window Sizing

- Window size calculated from: `(button_size × columns)` by `(button_size × rows)` + padding/margins
- **Window is not resizable** (fixed size)

### Empty Grid Slots

- Display a **question mark (`?`) placeholder icon**
- Clicking logs: `"Empty slot clicked: button-{row}-{column}"` (e.g., `button-0-2`)
- No action executed

### Missing Icons

- If a configured button's icon file doesn't exist, show the **question mark placeholder**

### Window Behavior

- Default Qt window behavior (no always-on-top, no tray, no position memory)

## Execution Behavior

### Process Execution

- **Fire and forget** – clicking a button starts the process without blocking the UI
- Commands run with the application directory as the working directory

### Error Handling

- If a command fails to start (bad path, permission denied, etc.), **log the error** (no popup)

### Logging

All logs written to **both**:
- `stdout` (console)
- `deckly.log` file in the application directory

Log events include:
- Button clicks (with button label or position)
- Empty slot clicks (`button-{row}-{column}`)
- Command execution attempts
- Command execution errors

---

## Test Configuration

For initial testing, the app uses an **animal sounds theme**:

### Sample Buttons

| Button | Label | Icon              | Action                         |
|--------|-------|-------------------|--------------------------------|
| 1      | Cat   | `icons/cat.png`   | Play `sounds/meow.wav`         |
| 2      | Dog   | `icons/dog.png`   | Play `sounds/bark.wav`         |
| 3      | Duck  | `icons/duck.png`  | Play `sounds/quack.wav`        |
| 4      | Cow   | `icons/cow.png`   | Play `sounds/moo.wav`          |

### Sound Player Script

**`scripts/play_sound.py`** – plays a WAV file passed as an argument:

```python
import sys
import winsound

def main():
    if len(sys.argv) < 2:
        print("Usage: python play_sound.py <sound_file>")
        return
    sound_file = sys.argv[1]
    print(f"Playing: {sound_file}")
    winsound.PlaySound(sound_file, winsound.SND_FILENAME)

if __name__ == "__main__":
    main()
```

### Test config.json

```json
{
  "grid": {
    "rows": 2,
    "columns": 2
  },
  "buttons": [
    {
      "row": 0,
      "column": 0,
      "label": "Cat",
      "icon": "icons/cat.png",
      "cmd": "python",
      "params": ["scripts/play_sound.py", "sounds/meow.wav"]
    },
    {
      "row": 0,
      "column": 1,
      "label": "Dog",
      "icon": "icons/dog.png",
      "cmd": "python",
      "params": ["scripts/play_sound.py", "sounds/bark.wav"]
    },
    {
      "row": 1,
      "column": 0,
      "label": "Duck",
      "icon": "icons/duck.png",
      "cmd": "python",
      "params": ["scripts/play_sound.py", "sounds/quack.wav"]
    },
    {
      "row": 1,
      "column": 1,
      "label": "Cow",
      "icon": "icons/cow.png",
      "cmd": "python",
      "params": ["scripts/play_sound.py", "sounds/moo.wav"]
    }
  ]
}
```

---

## Hello World Test Script (Alternative)

For basic file-creation testing:

**`scripts/hello_world.py`**

```python
import sys

def main():
    button_id = sys.argv[1] if len(sys.argv) > 1 else "unknown"
    filename = f"hello-world-button-{button_id}.txt"
    with open(filename, "w") as f:
        f.write(f"Hello from button {button_id}!\n")
    print(f"Created: {filename}")

if __name__ == "__main__":
    main()
```

Running `python scripts/hello_world.py 1` creates `hello-world-button-1.txt`.

---

## Project Structure

```
deckly/
├── main.py              # Application entry point
├── config.json          # Button configuration
├── deckly.log           # Log file (generated at runtime)
├── SPEC.md              # This spec document
├── icons/               # Button icons
│   ├── placeholder.png  # Question mark placeholder icon
│   ├── cat.png          # Cat icon
│   ├── dog.png          # Dog icon
│   ├── duck.png         # Duck icon
│   └── cow.png          # Cow icon
├── sounds/              # Sound files
│   ├── meow.wav         # Cat sound
│   ├── bark.wav         # Dog sound
│   ├── quack.wav        # Duck sound
│   └── moo.wav          # Cow sound
└── scripts/             # Action scripts
    ├── hello_world.py   # File creation test script
    └── play_sound.py    # Sound player script
```

---

## Future Considerations (Out of Scope for MVP)

- Hot-reload config on file change
- Drag-and-drop button reordering
- Multiple pages/profiles
- Custom themes/styling
- System tray integration
- Keyboard shortcuts for buttons

---

## MVP Acceptance Criteria

1. App loads `config.json` from the application directory
2. If config is missing/invalid, show modal with expected path and exit
3. Button size dynamically calculated from primary monitor resolution (60-120px range)
4. Window size auto-calculated from grid dimensions; **not resizable**
5. Configured buttons show their PNG icon (or `?` placeholder if missing)
6. Empty grid slots show `?` placeholder icon
7. Button labels appear below icons (Stream Deck style)
8. Clicking a configured button executes `cmd` with `params` (fire and forget)
9. Clicking an empty slot logs `button-{row}-{column}` (no action)
10. All events logged to `stdout` and `deckly.log`
11. Command errors are logged (not shown to user)
12. Animal sound test buttons play corresponding WAV files when clicked
