# VolumeLimiter

A simple macOS volume limiter that clamps the current system output volume to a single configurable ceiling in the 75–100 dB range.

## How it works

The script reads the current macOS output volume and applies a ceiling so it never exceeds the configured limit. The default limit is 85 dB, and the interface stays intentionally simple: one parameter, one limit.

## Usage

Run the script with:

```bash
./launch_volume_limiter.sh
```

Set a custom limit with:

```bash
VOLUME_LIMIT_DB=90 ./launch_volume_limiter.sh
```

## Testing

```bash
make test
```

## Notes

- The implementation uses macOS's built-in `osascript` command.
- It is designed to work on modern macOS versions by relying on the standard scripting interface.
- On non-macOS systems, the script reports that volume control is unavailable.
