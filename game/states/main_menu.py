"""Main menu state with animated background."""

from __future__ import annotations

import math
from typing import TYPE_CHECKING

import pygame

from game.constants import Colors, WINDOW_WIDTH, WINDOW_HEIGHT, StateID, CELL_SIZE, GRID_COLS, GRID_ROWS
from game.states.base import State
from game.ui.components import Button, draw_text, draw_overlay, Panel

if TYPE_CHECKING:
    from game.game import Game


class MainMenuState(State):
    def __init__(self, game: Game) -> None:
        super().__init__(game)
        cx = WINDOW_WIDTH // 2
        self.buttons = [
            Button("Play", cx, 280),
            Button("Game Mode", cx, 340),
            Button("Settings", cx, 400),
            Button("Quit", cx, 460),
        ]
        self.selected = 0
        self.buttons[0].selected = True
        self._time = 0.0

    def enter(self) -> None:
        self.selected = 0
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

    def _update_selection(self) -> None:
        for i, btn in enumerate(self.buttons):
            btn.selected = i == self.selected

    def _activate(self) -> None:
        match self.selected:
            case 0:
                self.game.change_state(StateID.PLAYING)
            case 1:
                self.game.change_state(StateID.MODE_SELECT)
            case 2:
                self.game.change_state(StateID.SETTINGS)
            case 3:
                self.game.quit()

    def update(self, dt: float) -> None:
        self._time += dt
        for btn in self.buttons:
            btn.update(dt)

    def draw(self, surface: pygame.Surface) -> None:
        surface.fill(Colors.BG_DARK)

        # Animated grid background
        self._draw_bg_grid(surface)

        # Title
        draw_text(
            surface, "SNAKE", WINDOW_WIDTH // 2, 130,
            Colors.ACCENT, size=72, center=True, shadow=True,
        )
        draw_text(
            surface, "A Python + Pygame Project", WINDOW_WIDTH // 2, 195,
            Colors.TEXT_DIM, size=16, center=True,
        )

        for btn in self.buttons:
            btn.draw(surface)

        # Footer
        draw_text(
            surface, "Arrow Keys / WASD to navigate  •  Enter to select",
            WINDOW_WIDTH // 2, WINDOW_HEIGHT - 35,
            Colors.TEXT_DIM, size=14, center=True,
        )

    def _draw_bg_grid(self, surface: pygame.Surface) -> None:
        """Subtle animated checker cells."""
        for col in range(GRID_COLS):
            for row in range(GRID_ROWS):
                if (col + row) % 2 == 0:
                    alpha = int(6 + 3 * math.sin(self._time * 1.5 + col * 0.3 + row * 0.3))
                    s = pygame.Surface((CELL_SIZE, CELL_SIZE), pygame.SRCALPHA)
                    s.fill((255, 255, 255, alpha))
                    surface.blit(s, (col * CELL_SIZE, row * CELL_SIZE))
