"""HUD overlay — score, high score, level, timer."""

from __future__ import annotations

import pygame

from game.constants import Colors, WINDOW_WIDTH, WINDOW_HEIGHT, GameMode
from game.ui.components import draw_text, FontCache


class HUD:
    def draw(
        self,
        surface: pygame.Surface,
        score: int,
        high_score: int,
        level: int,
        mode: GameMode,
        time_left: float | None = None,
    ) -> None:
        # Top bar background
        bar_height = 36
        bar_surf = pygame.Surface((WINDOW_WIDTH, bar_height), pygame.SRCALPHA)
        bar_surf.fill((12, 12, 18, 200))
        surface.blit(bar_surf, (0, 0))

        # Score
        draw_text(surface, f"SCORE  {score}", 16, 8, Colors.TEXT, size=18)

        # High score
        draw_text(surface, f"BEST  {high_score}", WINDOW_WIDTH // 2, 8, Colors.TEXT_DIM, size=18, center=True)

        # Level / Speed (right-aligned)
        level_text = f"LVL {level}"
        font = FontCache.get(18)
        lw = font.size(level_text)[0]
        draw_text(surface, level_text, WINDOW_WIDTH - 16 - lw, 8, Colors.ACCENT, size=18)

        # Mode indicator
        mode_name = mode.name.capitalize()
        mw = FontCache.get(14).size(mode_name)[0]
        draw_text(surface, mode_name, WINDOW_WIDTH - 24 - lw - mw, 8, Colors.TEXT_DIM, size=14)

        # Timer for timed mode
        if time_left is not None:
            mins = int(time_left) // 60
            secs = int(time_left) % 60
            color = Colors.DANGER if time_left < 15 else Colors.TEXT
            draw_text(
                surface,
                f"{mins}:{secs:02d}",
                WINDOW_WIDTH // 2,
                WINDOW_HEIGHT - 30,
                color,
                size=22,
                center=True,
            )

        # Separator line
        pygame.draw.line(surface, Colors.BUTTON_BORDER, (0, bar_height), (WINDOW_WIDTH, bar_height))

        # Separator line
        pygame.draw.line(surface, Colors.BUTTON_BORDER, (0, bar_height), (WINDOW_WIDTH, bar_height))
