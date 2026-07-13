import os
import subprocess
import sys
from typing import Optional

DEFAULT_LIMIT_DB = 85
MIN_LIMIT_DB = 75
MAX_LIMIT_DB = 100


def normalize_limit(limit: int) -> int:
    """Normalize a user-provided volume limit into the supported 75-100 dB range."""
    if limit < MIN_LIMIT_DB:
        return MIN_LIMIT_DB
    if limit > MAX_LIMIT_DB:
        return MAX_LIMIT_DB
    return limit


def clamp_volume(volume: int, limit: int) -> int:
    """Clamp a volume value to a maximum limit."""
    normalized_limit = normalize_limit(limit)
    return min(volume, normalized_limit)


def get_current_volume() -> Optional[int]:
    """Return the current macOS output volume as a percentage, if available."""
    if sys.platform != "darwin":
        return None

    try:
        output = subprocess.check_output(
            ["osascript", "-e", 'output volume of (get volume settings)'],
            stderr=subprocess.DEVNULL,
            text=True,
        )
        return int(output.strip())
    except (subprocess.CalledProcessError, ValueError, FileNotFoundError):
        return None


def set_volume(volume: int, limit: Optional[int] = None) -> Optional[int]:
    """Set the system volume, clamped to the configured limit when provided."""
    if sys.platform != "darwin":
        return None

    limit_value = normalize_limit(limit) if limit is not None else DEFAULT_LIMIT_DB
    target = clamp_volume(volume, limit_value)

    try:
        subprocess.check_call(["osascript", "-e", f"set volume output volume {target}"])
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None

    return target


def main() -> int:
    limit = int(os.environ.get("VOLUME_LIMIT_DB", str(DEFAULT_LIMIT_DB)))
    current = get_current_volume()

    if current is None:
        print("Unable to read macOS output volume.")
        return 1

    target = set_volume(current, limit)
    if target is None:
        print("Unable to set macOS output volume.")
        return 1

    print(f"Volume clamped to {target} dB using limit {limit} dB")
    return 0


if __name__ == "__main__":
    main()
