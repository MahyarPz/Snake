"""Reusable UI components: buttons, labels, panels."""

from __future__ import annotations

from typing import Optional

import pygame

from game.constants import Colors


class FontCache:
    """Lazy-loaded font cache to avoid repeated font creation."""

    _fonts: dict[tuple[Optional[str], int], pygame.font.Font] = {}

    @classmethod
    def get(cls, size: int, name: Optional[str] = None) -> pygame.font.Font:
        key = (name, size)
        if key not in cls._fonts:
            cls._fonts[key] = pygame.font.SysFont(name or "segoeui,arial,helvetica", size)
        return cls._fonts[key]


def draw_text(
    surface: pygame.Surface,
    text: str,
    x: int,
    y: int,
    color: tuple = Colors.TEXT,
    size: int = 24,
    font_name: Optional[str] = None,
    center: bool = False,
    shadow: bool = False,
) -> pygame.Rect:
    font = FontCache.get(size, font_name)
    if shadow:
        shadow_surf = font.render(text, True, (0, 0, 0))
        if center:
            sr = shadow_surf.get_rect(center=(x + 2, y + 2))
        else:
            sr = shadow_surf.get_rect(topleft=(x + 2, y + 2))
        surface.blit(shadow_surf, sr)

    text_surf = font.render(text, True, color)
    if center:
        rect = text_surf.get_rect(center=(x, y))
    else:
        rect = text_surf.get_rect(topleft=(x, y))
    surface.blit(text_surf, rect)
    return rect


class Button:
    def __init__(
        self,
        text: str,
        x: int,
        y: int,
        width: int = 220,
        height: int = 48,
        font_size: int = 22,
    ) -> None:
        self.text = text
        self.rect = pygame.Rect(x - width // 2, y - height // 2, width, height)
        self.font_size = font_size
        self.selected = False
        self._hover_anim = 0.0

    def update(self, dt: float) -> None:
        target = 1.0 if self.selected else 0.0
        self._hover_anim += (target - self._hover_anim) * min(1.0, dt * 12)

    def draw(self, surface: pygame.Surface) -> None:
        t = self._hover_anim
        bg = _lerp_color(Colors.BUTTON_BG, Colors.BUTTON_HOVER, t)
        border = _lerp_color(Colors.BUTTON_BORDER, Colors.ACCENT, t)
        text_color = _lerp_color(Colors.TEXT_DIM, Colors.WHITE, t)

        pygame.draw.rect(surface, bg, self.rect, border_radius=8)
        pygame.draw.rect(surface, border, self.rect, width=2, border_radius=8)

        if self.selected:
            # Side accent bar
            bar = pygame.Rect(self.rect.x + 4, self.rect.y + 8, 3, self.rect.height - 16)
            pygame.draw.rect(surface, Colors.ACCENT, bar, border_radius=2)

        draw_text(
            surface,
            self.text,
            self.rect.centerx,
            self.rect.centery,
            color=text_color,
            size=self.font_size,
            center=True,
        )


class Panel:
    """Semi-transparent rounded panel for overlays."""

    def __init__(self, x: int, y: int, width: int, height: int) -> None:
        self.rect = pygame.Rect(x - width // 2, y - height // 2, width, height)

    def draw(self, surface: pygame.Surface, alpha: int = 220) -> None:
        panel = pygame.Surface((self.rect.width, self.rect.height), pygame.SRCALPHA)
        pygame.draw.rect(
            panel,
            (*Colors.PANEL_BG[:3], alpha),
            (0, 0, self.rect.width, self.rect.height),
            border_radius=12,
        )
        pygame.draw.rect(
            panel,
            (*Colors.BUTTON_BORDER[:3], 120),
            (0, 0, self.rect.width, self.rect.height),
            width=1,
            border_radius=12,
        )
        surface.blit(panel, self.rect.topleft)


def draw_overlay(surface: pygame.Surface, alpha: int = 160) -> None:
    overlay = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, alpha))
    surface.blit(overlay, (0, 0))


def _lerp_color(
    c1: tuple[int, ...], c2: tuple[int, ...], t: float
) -> tuple[int, ...]:
    return tuple(int(a + (b - a) * t) for a, b in zip(c1, c2))
