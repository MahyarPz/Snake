"""Food entity with pulsing glow animation."""

from __future__ import annotations

import math
import random

import pygame

from game.constants import CELL_SIZE, Colors, GRID_COLS, GRID_ROWS


class Food:
    def __init__(self) -> None:
        self.position: tuple[int, int] = (0, 0)
        self._pulse_time = 0.0

    def spawn(self, occupied: set[tuple[int, int]]) -> None:
        """Place food on a random free cell."""
        while True:
            pos = (random.randint(0, GRID_COLS - 1), random.randint(0, GRID_ROWS - 1))
            if pos not in occupied:
                self.position = pos
                self._pulse_time = 0.0
                return

    def update(self, dt: float) -> None:
        self._pulse_time += dt

    def draw(self, surface: pygame.Surface, shake_offset: tuple[int, int] = (0, 0)) -> None:
        ox, oy = shake_offset
        gx, gy = self.position
        x = gx * CELL_SIZE + ox
        y = gy * CELL_SIZE + oy

        # Pulsing glow
        pulse = math.sin(self._pulse_time * 4) * 0.3 + 0.7
        glow_radius = int(CELL_SIZE * 0.7 * pulse)
        glow_surf = pygame.Surface((glow_radius * 2, glow_radius * 2), pygame.SRCALPHA)
        glow_color = (*Colors.FOOD_GLOW, int(60 * pulse))
        pygame.draw.circle(glow_surf, glow_color, (glow_radius, glow_radius), glow_radius)
        surface.blit(
            glow_surf,
            (x + CELL_SIZE // 2 - glow_radius, y + CELL_SIZE // 2 - glow_radius),
        )

        # Main food
        radius = int(CELL_SIZE * 0.35)
        center = (x + CELL_SIZE // 2, y + CELL_SIZE // 2)
        pygame.draw.circle(surface, Colors.FOOD, center, radius)
        # Highlight
        pygame.draw.circle(
            surface,
            (255, 150, 150),
            (center[0] - 2, center[1] - 2),
            max(2, radius // 3),
        )
