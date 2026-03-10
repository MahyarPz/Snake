"""Particle system for eat and death effects."""

from __future__ import annotations

import math
import random
from dataclasses import dataclass, field

import pygame

from game.constants import Colors, CELL_SIZE


@dataclass
class Particle:
    x: float
    y: float
    vx: float
    vy: float
    life: float
    max_life: float
    color: tuple[int, int, int]
    size: float

    @property
    def alpha(self) -> float:
        return max(0.0, self.life / self.max_life)


class ParticleSystem:
    def __init__(self) -> None:
        self.particles: list[Particle] = []

    def emit_eat(self, grid_x: int, grid_y: int) -> None:
        """Burst particles when food is eaten."""
        cx = grid_x * CELL_SIZE + CELL_SIZE // 2
        cy = grid_y * CELL_SIZE + CELL_SIZE // 2
        for _ in range(12):
            angle = random.uniform(0, math.tau)
            speed = random.uniform(60, 200)
            life = random.uniform(0.2, 0.5)
            color = random.choice(Colors.PARTICLE_EAT)
            self.particles.append(Particle(
                x=cx, y=cy,
                vx=math.cos(angle) * speed,
                vy=math.sin(angle) * speed,
                life=life, max_life=life,
                color=color,
                size=random.uniform(2, 5),
            ))

    def emit_death(self, grid_x: int, grid_y: int) -> None:
        """Burst particles on death."""
        cx = grid_x * CELL_SIZE + CELL_SIZE // 2
        cy = grid_y * CELL_SIZE + CELL_SIZE // 2
        for _ in range(25):
            angle = random.uniform(0, math.tau)
            speed = random.uniform(40, 180)
            life = random.uniform(0.3, 0.8)
            color = random.choice(Colors.PARTICLE_DIE)
            self.particles.append(Particle(
                x=cx, y=cy,
                vx=math.cos(angle) * speed,
                vy=math.sin(angle) * speed,
                life=life, max_life=life,
                color=color,
                size=random.uniform(3, 7),
            ))

    def update(self, dt: float) -> None:
        for p in self.particles:
            p.x += p.vx * dt
            p.y += p.vy * dt
            p.vy += 120 * dt  # gravity
            p.life -= dt
        self.particles = [p for p in self.particles if p.life > 0]

    def draw(self, surface: pygame.Surface, shake_offset: tuple[int, int] = (0, 0)) -> None:
        ox, oy = shake_offset
        for p in self.particles:
            alpha = p.alpha
            size = max(1, int(p.size * alpha))
            color = (*p.color, int(255 * alpha))
            s = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
            pygame.draw.circle(s, color, (size, size), size)
            surface.blit(s, (int(p.x) + ox - size, int(p.y) + oy - size))

    def clear(self) -> None:
        self.particles.clear()
