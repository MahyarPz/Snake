"""Mode selection state."""

from __future__ import annotations

from typing import TYPE_CHECKING

import pygame

from game.constants import Colors, WINDOW_WIDTH, WINDOW_HEIGHT, StateID, GameMode
from game.states.base import State
from game.ui.components import Button, draw_text, Panel

if TYPE_CHECKING:
    from game.game import Game

MODE_INFO = {
    GameMode.CLASSIC: "Classic snake with increasing speed and levels.",
    GameMode.TIMED: "Score as much as you can in 2 minutes!",
    GameMode.HARDCORE: "One life. Faster speed. Obstacles appear.",
}


class ModeSelectState(State):
    def __init__(self, game: Game) -> None:
        super().__init__(game)
        cx = WINDOW_WIDTH // 2
        self.buttons = [
            Button("Classic", cx, 260),
            Button("Timed", cx, 320),
            Button("Hardcore", cx, 380),
            Button("Back", cx, 460),
        ]
        self.modes = [GameMode.CLASSIC, GameMode.TIMED, GameMode.HARDCORE]
        self.selected = 0
        self.panel = Panel(cx, 200, 380, 340)

    def enter(self) -> None:
        idx = self.modes.index(self.game.game_mode) if self.game.game_mode in self.modes else 0
        self.selected = idx
        self._update_selection()

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.KEYDOWN:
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
            elif event.key == pygame.K_ESCAPE:
                self.game.change_state(StateID.MAIN_MENU)

    def _update_selection(self) -> None:
        for i, btn in enumerate(self.buttons):
            btn.selected = i == self.selected

    def _activate(self) -> None:
        if self.selected < len(self.modes):
            self.game.game_mode = self.modes[self.selected]
        self.game.change_state(StateID.MAIN_MENU)

    def update(self, dt: float) -> None:
        for btn in self.buttons:
            btn.update(dt)

    def draw(self, surface: pygame.Surface) -> None:
        surface.fill(Colors.BG_DARK)

        draw_text(
            surface, "SELECT MODE", WINDOW_WIDTH // 2, 100,
            Colors.ACCENT, size=36, center=True, shadow=True,
        )

        # Description of current hovered mode
        if self.selected < len(self.modes):
            desc = MODE_INFO[self.modes[self.selected]]
            draw_text(
                surface, desc, WINDOW_WIDTH // 2, 180,
                Colors.TEXT_DIM, size=16, center=True,
            )

        # Current mode indicator
        draw_text(
            surface, f"Current: {self.game.game_mode.name.capitalize()}",
            WINDOW_WIDTH // 2, 150, Colors.TEXT, size=18, center=True,
        )

        for btn in self.buttons:
            btn.draw(surface)
