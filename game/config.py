"""Runtime configuration and user settings with JSON persistence."""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Optional

DATA_DIR = Path(os.path.expanduser("~")) / ".snake_game"
SETTINGS_FILE = DATA_DIR / "settings.json"
HIGHSCORE_FILE = DATA_DIR / "highscores.json"


def _ensure_data_dir() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)


@dataclass
class Settings:
    sound_enabled: bool = True
    music_enabled: bool = True
    difficulty: str = "normal"  # easy, normal, hard
    fullscreen: bool = False

    def save(self) -> None:
        _ensure_data_dir()
        SETTINGS_FILE.write_text(json.dumps(asdict(self), indent=2))

    @classmethod
    def load(cls) -> "Settings":
        if SETTINGS_FILE.exists():
            try:
                data = json.loads(SETTINGS_FILE.read_text())
                return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})
            except (json.JSONDecodeError, TypeError):
                pass
        return cls()


@dataclass
class HighScores:
    classic: int = 0
    timed: int = 0
    hardcore: int = 0

    def update(self, mode: str, score: int) -> bool:
        """Update high score for mode. Returns True if new record."""
        current = getattr(self, mode, 0)
        if score > current:
            setattr(self, mode, score)
            self.save()
            return True
        return False

    def get(self, mode: str) -> int:
        return getattr(self, mode, 0)

    def save(self) -> None:
        _ensure_data_dir()
        HIGHSCORE_FILE.write_text(json.dumps(asdict(self), indent=2))

    @classmethod
    def load(cls) -> "HighScores":
        if HIGHSCORE_FILE.exists():
            try:
                data = json.loads(HIGHSCORE_FILE.read_text())
                return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})
            except (json.JSONDecodeError, TypeError):
                pass
        return cls()


# Difficulty presets: (speed_multiplier, obstacles_enabled)
DIFFICULTY_PRESETS = {
    "easy": (1.3, False),
    "normal": (1.0, False),
    "hard": (0.7, True),
}
