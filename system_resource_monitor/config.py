APP_TITLE = "System Resource Monitor"
WINDOW_SIZE = "1050x760"

# refresh settings
UPDATE_MS = 1000
PROCESS_EVERY = 5
HISTORY_SIZE = 60


MAX_ROWS = 40


# warning levels
WARN_LEVEL = 70
DANGER_LEVEL = 90

# colors
BG = "#0f1115"
CARD = "#181b22"
ACCENT = "#22d3ee"
TEXT = "#e5e7eb"
MUTED = "#8b93a1"
GOOD = "#22d3ee"
WARN = "#f59e0b"
DANGER = "#ef4444"
GRID = "#262b35"

FONT = "Segoe UI"

# processes we never kill
PROTECTED = [
    "system", "system idle process", "registry", "smss.exe", "csrss.exe",
    "wininit.exe", "winlogon.exe", "services.exe", "lsass.exe",
    "init", "systemd", "kthreadd",
]
