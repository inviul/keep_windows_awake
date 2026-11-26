# Keep Windows Awake

A lightweight Python utility that prevents Windows from becoming idle by gently nudging the mouse only when the user is inactive.

The script uses the native Windows User32 API through Python's built-in `ctypes` module and requires no external dependencies. It periodically checks whether the mouse has moved and, if the system appears idle, performs a tiny one-pixel mouse movement and immediately moves it back.

## Features

- Keeps Windows awake without modifying power settings
- Uses native Win32 APIs (`user32.dll`)
- No third-party dependencies
- Detects mouse activity before taking action
- Very low CPU and memory usage
- Configurable check interval
- Graceful shutdown with `Ctrl+C`
- No registry changes
- No administrator privileges required

## How It Works

The script monitors the current mouse position at regular intervals:

1. Stores the current cursor position.
2. Waits for the specified interval.
3. Checks the cursor position again.
4. If the cursor has moved, it assumes the user is active and does nothing.
5. If the cursor has not moved, it:
   - Moves the mouse 1 pixel to the right.
   - Waits 50 milliseconds.
   - Moves the mouse 1 pixel back to its original position.

Although the cursor ends up in the same location, Windows registers the movement as real mouse input and resets the idle timer.

## Requirements

- Windows 10 or later
- Python 3.8+

## Installation

Clone the repository:

```bash
git clone https://github.com/<your-username>/keep-windows-awake.git
cd keep-windows-awake
```

No additional packages are required.

## Usage

Run with the default interval of 60 seconds:

```bash
python keep_awake.py
```

Run with a custom interval:

```bash
python keep_awake.py --interval 180
```

The above example checks every 180 seconds (3 minutes).

## Command-Line Options

| Option | Description |
|----------|-------------|
| `--interval` | Number of seconds between activity checks |

Example:

```bash
python keep_awake.py --interval 120
```

## Example Output

```text
Nudging the mouse every 60 seconds while it is idle.
Press Ctrl+C to stop.

14:30:00 nudged the mouse
14:31:00 mouse in use, left it alone
14:32:00 nudged the mouse
```

## Technical Details

### Windows APIs Used

#### GetCursorPos

Retrieves the current cursor position.

```cpp
BOOL GetCursorPos(
    LPPOINT lpPoint
);
```

#### mouse_event

Generates mouse movement input.

```cpp
void mouse_event(
    DWORD dwFlags,
    DWORD dx,
    DWORD dy,
    DWORD dwData,
    ULONG_PTR dwExtraInfo
);
```

### Why Use `ctypes`?

Using Python's built-in `ctypes` module allows direct access to Windows APIs without requiring external libraries such as:

- pywin32
- pyautogui
- pynput

This keeps the script lightweight and portable.

## Security & Privacy

This script:

✅ Reads cursor position

✅ Generates tiny mouse movements

✅ Uses native Windows APIs

✅ Runs entirely locally

The script does **not**:

❌ Access the internet

❌ Collect user data

❌ Log keystrokes

❌ Capture screenshots

❌ Modify system settings

❌ Change power plans

❌ Require elevated privileges

## Limitations

### Mouse Activity Only

The script determines activity solely by checking mouse movement.

For example:

- User is typing continuously
- Mouse remains stationary

The script will still consider the mouse idle and may perform a nudge.

### Enterprise Policies

Some enterprise-managed systems use Group Policy, endpoint management solutions, or Modern Standby configurations that may ignore simulated input.

### Legacy API

The script uses `mouse_event()`, which is still supported but considered a legacy API. Newer Windows applications typically use `SendInput()`.

## Future Improvements

Potential enhancements include:

- Full idle detection using `GetLastInputInfo()`
- Keyboard-based keep-awake mode
- System tray integration
- Activity logging
- Randomized intervals
- GUI application
- Windows service support

## Performance

Typical resource usage:

| Resource | Usage |
|-----------|---------|
| CPU | Near 0% |
| Memory | Less than 10 MB |
| Network | None |
| Disk Activity | None |

## Stopping the Program

Press:

```text
Ctrl + C
```

The script exits gracefully:

```text
Stopped.
```

## License

MIT License

Feel free to use, modify, and distribute this project.

## Disclaimer

This tool is intended for legitimate productivity, monitoring, testing, presentation, and automation scenarios. Users should ensure compliance with their organization's IT and security policies.

---

Built with Python and the Windows Win32 API. No dependencies. No power-plan changes. Just a tiny mouse nudge when needed.
