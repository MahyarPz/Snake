"""Sound manager with graceful fallback if audio is unavailable."""

from __future__ import annotations

import os
import math
import struct
import wave
import tempfile
from pathlib import Path

import pygame


class SoundManager:
    """Generates and plays sound effects programmatically.

    All sounds are synthesized at runtime — no external asset files needed.
    If the audio system is unavailable, all calls are silently ignored.
    """

    def __init__(self, enabled: bool = True, music_enabled: bool = True) -> None:
        self.enabled = enabled
        self.music_enabled = music_enabled
        self._available = False
        self._sounds: dict[str, pygame.mixer.Sound] = {}
        self._init_audio()

    def _init_audio(self) -> None:
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init(frequency=22050, size=-16, channels=1, buffer=512)
            self._available = True
            self._generate_sounds()
        except Exception:
            self._available = False

    def _synth_tone(self, freq: float, duration: float, volume: float = 0.3,
                    wave_type: str = "sine") -> pygame.mixer.Sound:
        """Synthesize a simple tone and return as a pygame Sound."""
        sample_rate = 22050
        n_samples = int(sample_rate * duration)
        samples = []
        for i in range(n_samples):
            t = i / sample_rate
            # Envelope: quick attack, smooth release
            env = min(1.0, i / (sample_rate * 0.01)) * max(0.0, 1.0 - (i / n_samples) ** 0.5)
            if wave_type == "sine":
                val = math.sin(2 * math.pi * freq * t)
            elif wave_type == "square":
                val = 1.0 if math.sin(2 * math.pi * freq * t) > 0 else -1.0
            else:
                val = math.sin(2 * math.pi * freq * t)
            samples.append(int(val * volume * env * 32767))

        # Build WAV bytes in memory
        raw = struct.pack(f"<{len(samples)}h", *samples)
        tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
        try:
            with wave.open(tmp.name, "w") as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(sample_rate)
                wf.writeframes(raw)
            sound = pygame.mixer.Sound(tmp.name)
        finally:
            tmp.close()
            try:
                os.unlink(tmp.name)
            except OSError:
                pass
        return sound

    def _generate_sounds(self) -> None:
        """Pre-generate all game sound effects."""
        try:
            self._sounds["eat"] = self._synth_tone(520, 0.1, 0.25, "sine")
            self._sounds["eat2"] = self._synth_tone(660, 0.08, 0.2, "sine")
            self._sounds["die"] = self._synth_tone(150, 0.4, 0.3, "square")
            self._sounds["menu_move"] = self._synth_tone(400, 0.05, 0.15, "sine")
            self._sounds["menu_select"] = self._synth_tone(600, 0.08, 0.2, "sine")
            self._sounds["level_up"] = self._synth_tone(880, 0.15, 0.25, "sine")
            self._sounds["pause"] = self._synth_tone(300, 0.1, 0.15, "sine")
        except Exception:
            self._sounds.clear()

    def play(self, name: str) -> None:
        if self._available and self.enabled and name in self._sounds:
            try:
                self._sounds[name].play()
            except Exception:
                pass

    def play_eat(self) -> None:
        self.play("eat")
        self.play("eat2")

    def set_enabled(self, enabled: bool) -> None:
        self.enabled = enabled

    def set_music_enabled(self, enabled: bool) -> None:
        self.music_enabled = enabled
