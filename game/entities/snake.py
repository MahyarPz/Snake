"""Snake entity with smooth movement, growth, and self-collision detection."""

from __future__ import annotations

import math
from collections import deque
from typing import Optional

import pygame

from game.constants import (
    CELL_SIZE, Colors, Direction, GRID_COLS, GRID_ROWS,
    INITIAL_SNAKE_LENGTH, OPPOSITE,
)


class Snake:
    def __init__(self) -> None:
        self.reset()

    def reset(self) -> None:
        cx, cy = GRID_COLS // 2, GRID_ROWS // 2
        self.segments: deque[tuple[int, int]] = deque()
        for i in range(INITIAL_SNAKE_LENGTH):
            self.segments.append((cx - i, cy))
        self.direction = Direction.RIGHT
        self._next_direction = Direction.RIGHT
        self._grow_pending = 0
        self.alive = True
        self._move_progress = 0.0

    @property
    def head(self) -> tuple[int, int]:
        return self.segments[0]

    def queue_direction(self, direction: Direction) -> None:
        """Queue a direction change, preventing 180-degree reversal."""
        if direction != OPPOSITE.get(self.direction):
            self._next_direction = direction

    def move(self) -> tuple[int, int]:
        """Advance the snake by one cell. Returns the new head position."""
        self.direction = self._next_direction
        dx, dy = self.direction.value
        hx, hy = self.head
        new_head = (hx + dx, hy + dy)
        self.segments.appendleft(new_head)

        if self._grow_pending > 0:
            self._grow_pending -= 1
        else:
            self.segments.pop()

        return new_head

    def grow(self, amount: int = 1) -> None:
        self._grow_pending += amount

    def check_self_collision(self) -> bool:
        body = set(list(self.segments)[1:])
        return self.head in body

    def check_wall_collision(self) -> bool:
        hx, hy = self.head
        return hx < 0 or hx >= GRID_COLS or hy < 0 or hy >= GRID_ROWS

    def occupies(self, pos: tuple[int, int]) -> bool:
        return pos in self.segments

    def draw(self, surface: pygame.Surface, shake_offset: tuple[int, int] = (0, 0)) -> None:
        ox, oy = shake_offset
        segments_list = list(self.segments)

        for i, (gx, gy) in enumerate(segments_list):
            x = gx * CELL_SIZE + ox
            y = gy * CELL_SIZE + oy

            if i == 0:
                color = Colors.SNAKE_HEAD
                # Slightly larger head
                rect = pygame.Rect(x + 1, y + 1, CELL_SIZE - 2, CELL_SIZE - 2)
                pygame.draw.rect(surface, color, rect, border_radius=6)
                # Eyes
                self._draw_eyes(surface, x, y)
            else:
                color = Colors.SNAKE_BODY if i % 2 == 0 else Colors.SNAKE_BODY_ALT
                rect = pygame.Rect(x + 2, y + 2, CELL_SIZE - 4, CELL_SIZE - 4)
                pygame.draw.rect(surface, color, rect, border_radius=4)

    def _draw_eyes(self, surface: pygame.Surface, x: int, y: int) -> None:
        dx_dir, dy_dir = self.direction.value
        cx = x + CELL_SIZE // 2
        cy = y + CELL_SIZE // 2
        eye_size = 3
        eye_offset = 5

        if self.direction in (Direction.LEFT, Direction.RIGHT):
            e1 = (cx + dx_dir * 4, cy - eye_offset)
            e2 = (cx + dx_dir * 4, cy + eye_offset)
        else:
            e1 = (cx - eye_offset, cy + dy_dir * 4)
            e2 = (cx + eye_offset, cy + dy_dir * 4)

        for pos in (e1, e2):
            pygame.draw.circle(surface, (255, 255, 255), pos, eye_size)
            pupil_pos = (pos[0] + dx_dir * 1, pos[1] + dy_dir * 1)
            pygame.draw.circle(surface, (20, 20, 30), pupil_pos, 2)

    def __len__(self) -> int:
        return len(self.segments)
