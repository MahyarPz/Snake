"""Base state class for the state machine."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

import pygame

if TYPE_CHECKING:
    from game.game import Game


class State(ABC):
    """Abstract base for all game states."""

    def __init__(self, game: Game) -> None:
        self.game = game

    def enter(self) -> None:
        """Called when this state becomes active."""

    def exit(self) -> None:
        """Called when leaving this state."""

    @abstractmethod
    def handle_event(self, event: pygame.event.Event) -> None: ...

    @abstractmethod
    def update(self, dt: float) -> None: ...

    @abstractmethod
    def draw(self, surface: pygame.Surface) -> None: ...
