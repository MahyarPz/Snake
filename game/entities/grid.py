"""Grid rendering — background, grid lines, and obstacle blocks."""

from __future__ import annotations

import random

import pygame

from game.constants import (
    CELL_SIZE, Colors, GRID_COLS, GRID_ROWS, WINDOW_WIDTH, WINDOW_HEIGHT,
)


class Grid:
    """Draws the background grid with subtle checker pattern."""

    def draw(self, surface: pygame.Surface, shake_offset: tuple[int, int] = (0, 0)) -> None:
        ox, oy = shake_offset
        surface.fill(Colors.BG_DARK)

        for col in range(GRID_COLS):
            for row in range(GRID_ROWS):
                x = col * CELL_SIZE + ox
                y = row * CELL_SIZE + oy
                if (col + row) % 2 == 0:
                    pygame.draw.rect(surface, Colors.BG_GRID, (x, y, CELL_SIZE, CELL_SIZE))


class Obstacles:
    """Manages obstacle blocks that appear at higher levels in hard difficulty."""

    def __init__(self) -> None:
        self.blocks: set[tuple[int, int]] = set()

    def generate(self, level: int, snake_positions: set[tuple[int, int]], food_pos: tuple[int, int]) -> None:
        """Generate obstacle blocks for a given level. More blocks at higher levels."""
        self.blocks.clear()
        if level < 3:
            return

        count = min((level - 2) * 2, 20)
        forbidden = snake_positions | {food_pos}
        # Keep a margin around center for spawning safety
        margin = 3
        cx, cy = GRID_COLS // 2, GRID_ROWS // 2

        attempts = 0
        while len(self.blocks) < count and attempts < 500:
            bx = random.randint(1, GRID_COLS - 2)
            by = random.randint(1, GRID_ROWS - 2)
            pos = (bx, by)
            if pos not in forbidden and abs(bx - cx) + abs(by - cy) > margin:
                self.blocks.add(pos)
            attempts += 1

    def collides(self, pos: tuple[int, int]) -> bool:
        return pos in self.blocks

    def draw(self, surface: pygame.Surface, shake_offset: tuple[int, int] = (0, 0)) -> None:
        ox, oy = shake_offset
        for bx, by in self.blocks:
            x = bx * CELL_SIZE + ox
            y = by * CELL_SIZE + oy
            rect = pygame.Rect(x + 1, y + 1, CELL_SIZE - 2, CELL_SIZE - 2)
            pygame.draw.rect(surface, Colors.OBSTACLE, rect, border_radius=3)
            pygame.draw.rect(surface, Colors.OBSTACLE_EDGE, rect, width=1, border_radius=3)
