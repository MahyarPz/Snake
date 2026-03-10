"""Game-over state with score display and restart option."""

from __future__ import annotations

from typing import TYPE_CHECKING

import pygame

from game.constants import Colors, WINDOW_WIDTH, WINDOW_HEIGHT, StateID
from game.states.base import State
from game.ui.components import Button, draw_text, draw_overlay, Panel

if TYPE_CHECKING:
    from game.game import Game


class GameOverState(State):
    def __init__(self, game: Game) -> None:
        super().__init__(game)
        cx = WINDOW_WIDTH // 2
        cy = WINDOW_HEIGHT // 2
        self.panel = Panel(cx, cy, 360, 320)
        self.buttons = [
            Button("Play Again", cx, cy + 50),
            Button("Main Menu", cx, cy + 110),
        ]
        self.selected = 0
        self.buttons[0].selected = True
        self._anim_time = 0.0

    def enter(self) -> None:
        self.selected = 0
        self._update_selection()
        self._anim_time = 0.0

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
        match self.selected:
            case 0:
                self.game.change_state(StateID.PLAYING, reset=True)
            case 1:
                self.game.change_state(StateID.MAIN_MENU)

    def update(self, dt: float) -> None:
        self._anim_time += dt
        for btn in self.buttons:
            btn.update(dt)

    def draw(self, surface: pygame.Surface) -> None:
        # Show the dead game behind the overlay
        playing_state = self.game.states.get(StateID.PLAYING)
        if playing_state:
            playing_state.draw(surface)

        draw_overlay(surface, 180)
        self.panel.draw(surface)

        cx = WINDOW_WIDTH // 2
        cy = WINDOW_HEIGHT // 2

        draw_text(
            surface, "GAME OVER", cx, cy - 120,
            Colors.DANGER, size=42, center=True, shadow=True,
        )

        score = self.game.last_score
        draw_text(surface, f"Score: {score}", cx, cy - 60, Colors.TEXT, size=28, center=True)

        mode_key = self.game.game_mode.name.lower()
        best = self.game.high_scores.get(mode_key)
        draw_text(surface, f"Best: {best}", cx, cy - 25, Colors.TEXT_DIM, size=20, center=True)

        if self.game.last_was_record:
            draw_text(
                surface, "NEW HIGH SCORE!", cx, cy + 5,
                Colors.ACCENT, size=22, center=True,
            )

        for btn in self.buttons:
            btn.draw(surface)
