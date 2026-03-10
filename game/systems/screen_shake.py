"""Screen-shake effect system."""

from __future__ import annotations

import random


class ScreenShake:
    def __init__(self) -> None:
        self._intensity = 0.0
        self._duration = 0.0
        self._timer = 0.0
        self.offset: tuple[int, int] = (0, 0)

    def trigger(self, intensity: float = 6.0, duration: float = 0.15) -> None:
        self._intensity = intensity
        self._duration = duration
        self._timer = duration

    def update(self, dt: float) -> None:
        if self._timer > 0:
            self._timer -= dt
            frac = self._timer / self._duration
            mag = int(self._intensity * frac)
            self.offset = (
                random.randint(-mag, mag),
                random.randint(-mag, mag),
            )
        else:
            self.offset = (0, 0)
