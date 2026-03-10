"""Paused state — overlay on the gameplay."""

from __future__ import annotations

from typing import TYPE_CHECKING

import pygame

from game.constants import Colors, WINDOW_WIDTH, WINDOW_HEIGHT, StateID
from game.states.base import State
from game.ui.components import Button, draw_text, draw_overlay, Panel

if TYPE_CHECKING:
    from game.game import Game


class PausedState(State):
    def __init__(self, game: Game) -> None:
        super().__init__(game)
        cx = WINDOW_WIDTH // 2
        self.panel = Panel(cx, WINDOW_HEIGHT // 2, 300, 280)
        self.buttons = [
            Button("Resume", cx, WINDOW_HEIGHT // 2 - 30),
            Button("Restart", cx, WINDOW_HEIGHT // 2 + 30),
            Button("Main Menu", cx, WINDOW_HEIGHT // 2 + 90),
        ]
        self.selected = 0
        self.buttons[0].selected = True

    def enter(self) -> None:
        self.selected = 0
        self._update_selection()

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE or event.key == pygame.K_p:
                self.game.sound.play("pause")
                self.game.change_state(StateID.PLAYING, reset=False)
                return
            if event.key in (pygame.K_UP, pygame.K_w):
                self.selected = (self.selected - 1) % len(self.buttons)
                self._update_selection()
                self.game.sound.play("menu_move")
            elif event.key in (pygame.K_DOWN, pygame.K_s):
                self.selected = (self.selected + 1) % len(self.buttons)
                self._update_selection()
                self.game.sound.play("menu_move")
            elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                self.game.sound.play("menu_select")
                self._activate()

    def _update_selection(self) -> None:
        for i, btn in enumerate(self.buttons):
            btn.selected = i == self.selected

    def _activate(self) -> None:
        match self.selected:
            case 0:
                self.game.change_state(StateID.PLAYING, reset=False)
            case 1:
                self.game.change_state(StateID.PLAYING, reset=True)
            case 2:
                self.game.change_state(StateID.MAIN_MENU)

    def update(self, dt: float) -> None:
        for btn in self.buttons:
            btn.update(dt)

    def draw(self, surface: pygame.Surface) -> None:
        # Draw the game behind the pause overlay
        playing_state = self.game.states.get(StateID.PLAYING)
        if playing_state:
            playing_state.draw(surface)

        draw_overlay(surface, 160)
        self.panel.draw(surface)

        draw_text(
            surface, "PAUSED", WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 100,
            Colors.ACCENT, size=36, center=True, shadow=True,
        )

        for btn in self.buttons:
            btn.draw(surface)
