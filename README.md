# Deckly

A Stream Deck-style launcher built with Python and PyQt6. Configure buttons via JSON to run any command with a single click.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![PyQt6](https://img.shields.io/badge/PyQt6-6.5+-green)

## Features

- **Configurable grid layout** - Define rows and columns in JSON
- **Custom icons** - PNG icons for each button
- **Fire-and-forget execution** - Run scripts or executables without blocking
- **Dynamic sizing** - Button size adapts to screen resolution
- **Placeholder slots** - Empty grid positions show a `?` icon

## Quick Start

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the app**
   ```bash
   python main.py
   ```

## Configuration

Edit `config.json` to customize your button grid:

```json
{
  "grid": {
    "rows": 2,
    "columns": 4
  },
  "buttons": [
    {
      "row": 0,
      "column": 0,
      "label": "My Button",
      "icon": "icons/myicon.png",
      "cmd": "python",
      "params": ["scripts/myscript.py", "arg1"]
    }
  ]
}
```

### Button Fields

| Field    | Description                                    |
|----------|------------------------------------------------|
| `row`    | Row position (0-indexed)                       |
| `column` | Column position (0-indexed)                    |
| `label`  | Text displayed below the icon                  |
| `icon`   | Path to PNG icon (relative or absolute)        |
| `cmd`    | Command to execute                             |
| `params` | Array of arguments to pass to the command      |

Empty grid slots (positions without a button defined) display a placeholder icon and log clicks.

## Project Structure

```
deckly/
├── main.py              # Application entry point
├── config.json          # Button configuration
├── requirements.txt     # Python dependencies
├── icons/               # Button icons
├── sounds/              # Test sound files
└── scripts/             # Test scripts
    ├── play_sound.py    # Plays WAV files
    └── hello_world.py   # Creates test files
```

## Test Configuration

The included `config.json` demonstrates the app with an animal sounds theme:

| Button | Sound |
|--------|-------|
| 🐱 Cat | meow  |
| 🐕 Dog | bark  |
| 🦆 Duck | quack |
| 🐄 Cow | moo   |

## Logging

All events are logged to both `stdout` and `deckly.log`:
- Button clicks
- Empty slot clicks
- Command execution attempts
- Errors

## Attribution

- App icon: "Layers" by Trinh Ho, from icon-icons.com, licensed under CC BY 4.0. Source: https://icon-icons.com/icon/layers/96727

## License

MIT
