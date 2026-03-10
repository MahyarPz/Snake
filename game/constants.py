"""Game-wide constants and enumerations."""

from enum import Enum, auto


# ── Display ──────────────────────────────────────────────────────────────────
WINDOW_TITLE = "Snake"
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
FPS = 60
CELL_SIZE = 25

GRID_COLS = WINDOW_WIDTH // CELL_SIZE   # 32
GRID_ROWS = WINDOW_HEIGHT // CELL_SIZE  # 24

# ── Gameplay ─────────────────────────────────────────────────────────────────
INITIAL_SNAKE_LENGTH = 3
BASE_MOVE_INTERVAL = 0.15          # seconds between moves at level 1
MIN_MOVE_INTERVAL = 0.05           # fastest possible
SPEED_DECREASE_PER_LEVEL = 0.012   # seconds shaved per level
SCORE_PER_FOOD = 10
SCORE_PER_LEVEL = 50               # points needed to advance one level
MAX_LEVEL = 20

# Timed mode
TIMED_MODE_SECONDS = 120

# ── Directions ───────────────────────────────────────────────────────────────
class Direction(Enum):
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)


OPPOSITE = {
    Direction.UP: Direction.DOWN,
    Direction.DOWN: Direction.UP,
    Direction.LEFT: Direction.RIGHT,
    Direction.RIGHT: Direction.LEFT,
}

# ── Game modes ───────────────────────────────────────────────────────────────
class GameMode(Enum):
    CLASSIC = auto()
    TIMED = auto()
    HARDCORE = auto()


# ── Game states ──────────────────────────────────────────────────────────────
class StateID(Enum):
    MAIN_MENU = auto()
    PLAYING = auto()
    PAUSED = auto()
    GAME_OVER = auto()
    SETTINGS = auto()
    MODE_SELECT = auto()


# ── Colors ───────────────────────────────────────────────────────────────────
class Colors:
    # Background
    BG_DARK = (18, 18, 24)
    BG_GRID = (24, 24, 32)
    GRID_LINE = (32, 32, 42)

    # Snake
    SNAKE_HEAD = (0, 220, 120)
    SNAKE_BODY = (0, 180, 100)
    SNAKE_BODY_ALT = (0, 160, 85)

    # Food
    FOOD = (255, 70, 70)
    FOOD_GLOW = (255, 100, 100)

    # Obstacles
    OBSTACLE = (80, 80, 100)
    OBSTACLE_EDGE = (100, 100, 120)

    # UI
    WHITE = (255, 255, 255)
    TEXT = (220, 220, 230)
    TEXT_DIM = (140, 140, 160)
    ACCENT = (0, 200, 120)
    ACCENT_DIM = (0, 140, 80)
    DANGER = (255, 70, 70)
    OVERLAY = (0, 0, 0, 180)

    # Menu
    BUTTON_BG = (40, 40, 55)
    BUTTON_HOVER = (55, 55, 75)
    BUTTON_BORDER = (70, 70, 90)
    PANEL_BG = (22, 22, 30)

    # Particles
    PARTICLE_EAT = [(0, 255, 140), (100, 255, 180), (200, 255, 220)]
    PARTICLE_DIE = [(255, 80, 80), (255, 140, 60), (255, 200, 60)]

    # HUD
    HUD_BG = (12, 12, 18, 200)
