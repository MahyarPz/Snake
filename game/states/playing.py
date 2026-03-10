"""Playing state — core gameplay loop."""

from __future__ import annotations

from typing import TYPE_CHECKING

import pygame

from game.constants import (
    BASE_MOVE_INTERVAL, Colors, Direction, GameMode, GRID_COLS, GRID_ROWS,
    MAX_LEVEL, MIN_MOVE_INTERVAL, OPPOSITE, SCORE_PER_FOOD,
    SCORE_PER_LEVEL, SPEED_DECREASE_PER_LEVEL, StateID,
    TIMED_MODE_SECONDS, WINDOW_WIDTH, WINDOW_HEIGHT,
)
from game.config import DIFFICULTY_PRESETS
from game.entities.food import Food
from game.entities.grid import Grid, Obstacles
from game.entities.snake import Snake
from game.systems.particles import ParticleSystem
from game.systems.screen_shake import ScreenShake
from game.states.base import State
from game.ui.hud import HUD

if TYPE_CHECKING:
    from game.game import Game


# Key→Direction mapping
_KEY_MAP = {
    pygame.K_UP: Direction.UP,
    pygame.K_w: Direction.UP,
    pygame.K_DOWN: Direction.DOWN,
    pygame.K_s: Direction.DOWN,
    pygame.K_LEFT: Direction.LEFT,
    pygame.K_a: Direction.LEFT,
    pygame.K_RIGHT: Direction.RIGHT,
    pygame.K_d: Direction.RIGHT,
}


class PlayingState(State):
    def __init__(self, game: Game) -> None:
        super().__init__(game)
        self.snake = Snake()
        self.food = Food()
        self.grid = Grid()
        self.obstacles = Obstacles()
        self.particles = ParticleSystem()
        self.shake = ScreenShake()
        self.hud = HUD()

        self.score = 0
        self.level = 1
        self._move_timer = 0.0
        self._time_left: float | None = None
        self._input_buffer: list[Direction] = []

    def enter(self) -> None:
        """Reset everything for a new game."""
        self.snake.reset()
        self.particles.clear()
        self.score = 0
        self.level = 1
        self._move_timer = 0.0
        self._input_buffer.clear()

        mode = self.game.game_mode
        self._time_left = TIMED_MODE_SECONDS if mode == GameMode.TIMED else None

        occupied = set(self.snake.segments)
        self.food.spawn(occupied)

        difficulty = self.game.settings.difficulty
        _, obstacles_on = DIFFICULTY_PRESETS.get(difficulty, (1.0, False))
        if mode == GameMode.HARDCORE or obstacles_on:
            self.obstacles.generate(self.level, occupied, self.food.position)
        else:
            self.obstacles.blocks.clear()

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE or event.key == pygame.K_p:
                self.game.sound.play("pause")
                self.game.change_state(StateID.PAUSED)
                return

            direction = _KEY_MAP.get(event.key)
            if direction is not None:
                # Buffer up to 2 inputs for responsiveness
                if len(self._input_buffer) < 2:
                    self._input_buffer.append(direction)

    def update(self, dt: float) -> None:
        self.food.update(dt)
        self.particles.update(dt)
        self.shake.update(dt)

        # Timed mode countdown
        if self._time_left is not None:
            self._time_left -= dt
            if self._time_left <= 0:
                self._time_left = 0
                self._die()
                return

        # Movement timing
        interval = self._move_interval()
        self._move_timer += dt

        if self._move_timer >= interval:
            self._move_timer -= interval
            self._process_input()
            new_head = self.snake.move()
            self._check_collisions(new_head)

    def _move_interval(self) -> float:
        difficulty = self.game.settings.difficulty
        speed_mult, _ = DIFFICULTY_PRESETS.get(difficulty, (1.0, False))
        base = BASE_MOVE_INTERVAL * speed_mult
        interval = base - (self.level - 1) * SPEED_DECREASE_PER_LEVEL

        if self.game.game_mode == GameMode.HARDCORE:
            interval *= 0.8

        return max(MIN_MOVE_INTERVAL, interval)

    def _process_input(self) -> None:
        if self._input_buffer:
            direction = self._input_buffer.pop(0)
            self.snake.queue_direction(direction)

    def _check_collisions(self, head: tuple[int, int]) -> None:
        # Wall collision
        if self.snake.check_wall_collision():
            self._die()
            return

        # Self collision
        if self.snake.check_self_collision():
            self._die()
            return

        # Obstacle collision
        if self.obstacles.collides(head):
            self._die()
            return

        # Food collision
        if head == self.food.position:
            self._eat()

    def _eat(self) -> None:
        self.snake.grow()
        self.score += SCORE_PER_FOOD
        self.game.sound.play_eat()
        self.particles.emit_eat(*self.food.position)
        self.shake.trigger(3, 0.08)

        # Level up
        new_level = min(MAX_LEVEL, self.score // SCORE_PER_LEVEL + 1)
        if new_level > self.level:
            self.level = new_level
            self.game.sound.play("level_up")
            self._regenerate_obstacles()

        # Respawn food
        occupied = set(self.snake.segments) | self.obstacles.blocks
        self.food.spawn(occupied)

    def _regenerate_obstacles(self) -> None:
        difficulty = self.game.settings.difficulty
        _, obstacles_on = DIFFICULTY_PRESETS.get(difficulty, (1.0, False))
        if self.game.game_mode == GameMode.HARDCORE or obstacles_on:
            occupied = set(self.snake.segments)
            self.obstacles.generate(self.level, occupied, self.food.position)

    def _die(self) -> None:
        self.snake.alive = False
        self.particles.emit_death(*self.snake.head)
        self.shake.trigger(8, 0.2)
        self.game.sound.play("die")

        mode_key = self.game.game_mode.name.lower()
        is_new_record = self.game.high_scores.update(mode_key, self.score)
        self.game.last_score = self.score
        self.game.last_was_record = is_new_record

        self.game.change_state(StateID.GAME_OVER)

    def draw(self, surface: pygame.Surface) -> None:
        offset = self.shake.offset

        self.grid.draw(surface, offset)
        self.obstacles.draw(surface, offset)
        self.food.draw(surface, offset)
        self.snake.draw(surface, offset)
        self.particles.draw(surface, offset)

        mode_key = self.game.game_mode.name.lower()
        self.hud.draw(
            surface,
            self.score,
            self.game.high_scores.get(mode_key),
            self.level,
            self.game.game_mode,
            self._time_left,
        )
