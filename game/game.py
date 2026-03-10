"""Central Game class — owns the Pygame window, state machine, and shared resources."""

from __future__ import annotations

import sys

import pygame

from game.config import HighScores, Settings
from game.constants import (
    FPS, GameMode, StateID, WINDOW_HEIGHT, WINDOW_TITLE, WINDOW_WIDTH,
)
from game.systems.sound import SoundManager


class Game:
    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption(WINDOW_TITLE)

        self.settings = Settings.load()
        self.high_scores = HighScores.load()
        self.game_mode = GameMode.CLASSIC

        # Display
        self._fullscreen = self.settings.fullscreen
        self.screen = self._create_display()
        self.clock = pygame.time.Clock()

        # Sound
        self.sound = SoundManager(
            enabled=self.settings.sound_enabled,
            music_enabled=self.settings.music_enabled,
        )

        # State machine
        self.states: dict[StateID, "State"] = {}
        self.current_state: "State | None" = None
        self._running = True

        # Shared data for game-over screen
        self.last_score = 0
        self.last_was_record = False

        self._init_states()

    def _create_display(self) -> pygame.Surface:
        flags = pygame.FULLSCREEN if self._fullscreen else 0
        return pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT), flags)

    def apply_fullscreen(self) -> None:
        self._fullscreen = self.settings.fullscreen
        self.screen = self._create_display()

    def _init_states(self) -> None:
        from game.states.main_menu import MainMenuState
        from game.states.playing import PlayingState
        from game.states.paused import PausedState
        from game.states.game_over import GameOverState
        from game.states.settings import SettingsState
        from game.states.mode_select import ModeSelectState

        self.states = {
            StateID.MAIN_MENU: MainMenuState(self),
            StateID.PLAYING: PlayingState(self),
            StateID.PAUSED: PausedState(self),
            StateID.GAME_OVER: GameOverState(self),
            StateID.SETTINGS: SettingsState(self),
            StateID.MODE_SELECT: ModeSelectState(self),
        }
        self.change_state(StateID.MAIN_MENU)

    def change_state(self, state_id: StateID, reset: bool = True) -> None:
        """Transition to a new state. If reset=True, call enter() on the new state."""
        if self.current_state:
            self.current_state.exit()
        self.current_state = self.states[state_id]
        if reset:
            self.current_state.enter()

    def quit(self) -> None:
        self._running = False

    def run(self) -> None:
        """Main game loop."""
        while self._running:
            dt = self.clock.tick(FPS) / 1000.0
            dt = min(dt, 0.05)  # clamp to prevent spiral

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self._running = False
                    break
                if self.current_state:
                    self.current_state.handle_event(event)

            if not self._running:
                break

            if self.current_state:
                self.current_state.update(dt)
                self.current_state.draw(self.screen)

            pygame.display.flip()

        pygame.quit()
        sys.exit()
