"""Settings state — sound, music, difficulty toggles."""

from __future__ import annotations

from typing import TYPE_CHECKING

import pygame

from game.constants import Colors, WINDOW_WIDTH, WINDOW_HEIGHT, StateID
from game.states.base import State
from game.ui.components import Button, draw_text

if TYPE_CHECKING:
    from game.game import Game

DIFFICULTIES = ["easy", "normal", "hard"]


class SettingsState(State):
    def __init__(self, game: Game) -> None:
        super().__init__(game)
        cx = WINDOW_WIDTH // 2
        self.items = ["sound", "music", "difficulty", "fullscreen", "back"]
        self.buttons: list[Button] = []
        self.selected = 0
        self._rebuild_buttons()

    def enter(self) -> None:
        self.selected = 0
        self._rebuild_buttons()

    def _rebuild_buttons(self) -> None:
        cx = WINDOW_WIDTH // 2
        settings = self.game.settings
        labels = [
            f"Sound: {'ON' if settings.sound_enabled else 'OFF'}",
            f"Music: {'ON' if settings.music_enabled else 'OFF'}",
            f"Difficulty: {settings.difficulty.capitalize()}",
            f"Fullscreen: {'ON' if settings.fullscreen else 'OFF'}",
            "Back",
        ]
        self.buttons = [
            Button(label, cx, 200 + i * 60, width=280)
            for i, label in enumerate(labels)
        ]
        self._update_selection()

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_UP, pygame.K_w):
                self.selected = (self.selected - 1) % len(self.items)
                self._update_selection()
                self.game.sound.play("menu_move")
            elif event.key in (pygame.K_DOWN, pygame.K_s):
                self.selected = (self.selected + 1) % len(self.items)
                self._update_selection()
                self.game.sound.play("menu_move")
            elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                self.game.sound.play("menu_select")
                self._toggle()
            elif event.key == pygame.K_ESCAPE:
                self._save_and_back()

    def _update_selection(self) -> None:
        for i, btn in enumerate(self.buttons):
            btn.selected = i == self.selected

    def _toggle(self) -> None:
        s = self.game.settings
        match self.items[self.selected]:
            case "sound":
                s.sound_enabled = not s.sound_enabled
                self.game.sound.set_enabled(s.sound_enabled)
            case "music":
                s.music_enabled = not s.music_enabled
                self.game.sound.set_music_enabled(s.music_enabled)
            case "difficulty":
                idx = DIFFICULTIES.index(s.difficulty)
                s.difficulty = DIFFICULTIES[(idx + 1) % len(DIFFICULTIES)]
            case "fullscreen":
                s.fullscreen = not s.fullscreen
                self.game.apply_fullscreen()
            case "back":
                self._save_and_back()
                return
        self._rebuild_buttons()

    def _save_and_back(self) -> None:
        self.game.settings.save()
        self.game.change_state(StateID.MAIN_MENU)

    def update(self, dt: float) -> None:
        for btn in self.buttons:
            btn.update(dt)

    def draw(self, surface: pygame.Surface) -> None:
        surface.fill(Colors.BG_DARK)

        draw_text(
            surface, "SETTINGS", WINDOW_WIDTH // 2, 100,
            Colors.ACCENT, size=36, center=True, shadow=True,
        )

        for btn in self.buttons:
            btn.draw(surface)

        draw_text(
            surface, "Enter to toggle  •  Esc to go back",
            WINDOW_WIDTH // 2, WINDOW_HEIGHT - 35,
            Colors.TEXT_DIM, size=14, center=True,
        )
