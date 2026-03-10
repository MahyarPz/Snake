# 🐍 Snake

A polished, portfolio-quality Snake game built entirely in Python with Pygame.  
Clean architecture, modern dark UI, multiple game modes, and juicy effects — designed to showcase professional Python game development.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame--CE-2.5+-green)
![License](https://img.shields.io/badge/License-MIT-blue)

---

## Features

- **Classic Snake Gameplay** — responsive grid-based movement with smooth controls
- **Multiple Game Modes**
  - **Classic** — increasing speed and level progression
  - **Timed** — score as much as you can in 2 minutes
  - **Hardcore** — faster speed, obstacles, and no mercy
- **Difficulty Settings** — Easy, Normal, and Hard presets
- **Level Progression** — speed increases and obstacles appear at higher levels
- **Polish & Juice**
  - Particle effects on eating and death
  - Screen shake on collisions
  - Pulsing food glow
  - Snake eyes that follow direction
- **Full Menu System** — Main menu, pause, game over, settings, and mode select — all keyboard-navigable
- **HUD** — live score, high score, level indicator, and countdown timer
- **Persistent High Scores** — saved locally per game mode
- **Settings** — toggle sound, music, difficulty, and fullscreen
- **Programmatic Audio** — all sound effects synthesized at runtime (no asset files needed)
- **Graceful Fallbacks** — runs cleanly even if audio hardware is unavailable

## Tech Stack

| Component | Technology |
|-----------|------------|
| Language | Python 3.10+ |
| Framework | Pygame-CE 2.5+ (drop-in Pygame replacement) |
| Architecture | State machine with modular entity/system design |
| Audio | Runtime waveform synthesis |
| Data | JSON persistence for settings and high scores |

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/Snake.git
cd Snake

# Create a virtual environment (recommended)
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate  # macOS / Linux

# Install dependencies
pip install -r requirements.txt
```

## How to Run

```bash
python main.py
```

## Windows EXE (No Python Needed)

Run the packaged app directly:

```powershell
.\dist\Snake.exe
```

Rebuild the EXE:

```powershell
./build_exe.ps1
```

Manual build command:

```powershell
pyinstaller --noconfirm --clean snake.spec
```

## Controls

| Key | Action |
|-----|--------|
| `Arrow Keys` / `WASD` | Move snake / Navigate menus |
| `Enter` / `Space` | Select menu item |
| `Esc` / `P` | Pause / Resume |
| `Esc` | Back (in menus) |

## Project Structure

```
Snake/
├── main.py                  # Entry point
├── requirements.txt
├── .gitignore
├── README.md
└── game/
    ├── __init__.py
    ├── game.py              # Central game class & main loop
    ├── config.py            # Settings & high score persistence
    ├── constants.py         # Colors, dimensions, enums, tuning
    ├── entities/
    │   ├── snake.py         # Snake entity
    │   ├── food.py          # Food with pulse animation
    │   └── grid.py          # Grid rendering & obstacles
    ├── states/
    │   ├── base.py          # Abstract state base class
    │   ├── main_menu.py     # Main menu
    │   ├── playing.py       # Core gameplay
    │   ├── paused.py        # Pause overlay
    │   ├── game_over.py     # Game over screen
    │   ├── settings.py      # Settings menu
    │   └── mode_select.py   # Game mode selection
    ├── systems/
    │   ├── particles.py     # Particle effects
    │   ├── screen_shake.py  # Screen shake effect
    │   └── sound.py         # Programmatic sound synthesis
    └── ui/
        ├── components.py    # Buttons, panels, text helpers
        └── hud.py           # Score, level, timer display
```

## Architecture Highlights

- **State Machine** — each screen (menu, gameplay, pause, game over, settings) is an isolated state with its own input handling, update logic, and rendering
- **Entity-System Separation** — game objects (snake, food, obstacles) are separate from systems (particles, shake, sound)
- **Input Buffering** — up to 2 inputs are buffered to prevent missed keypresses during fast play
- **Difficulty Scaling** — move interval decreases per level with configurable difficulty multipliers
- **Zero External Assets** — all visuals are drawn programmatically, all sounds are synthesized at runtime

## Possible Future Improvements

- Multiplayer / split-screen mode
- Power-ups (speed boost, invincibility, score multiplier)
- Online leaderboard
- Custom themes / color schemes
- Replay system
- Mobile / touch support via Pygame CE
- Animated menu transitions

## License

MIT — free to use, modify, and share.
