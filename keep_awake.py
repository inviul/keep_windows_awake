"""Keep Windows awake by nudging the mouse while you are idle.

Uses only the normal cursor API (user32). It does not call kernel32 and
does not change the power plan. Press Ctrl+C to stop.

    python keep_awake.py
    python keep_awake.py --interval 180
"""

import argparse
import sys
import time

if sys.platform != "win32":
    sys.exit("This script moves the Windows mouse pointer. Run it on Windows.")

import ctypes
from ctypes import wintypes


class POINT(ctypes.Structure):
    _fields_ = [("x", wintypes.LONG), ("y", wintypes.LONG)]


MOUSEEVENTF_MOVE = 0x0001

user32 = ctypes.WinDLL("user32", use_last_error=True)
user32.GetCursorPos.argtypes = [ctypes.POINTER(POINT)]
user32.GetCursorPos.restype = wintypes.BOOL
# dx and dy are signed pixel steps. Declaring them as signed avoids
# a negative step being turned into a huge unsigned jump.
user32.mouse_event.argtypes = [
    wintypes.DWORD,
    ctypes.c_long,
    ctypes.c_long,
    wintypes.DWORD,
    ctypes.c_size_t,
]
user32.mouse_event.restype = None


def cursor_position():
    point = POINT()
    if not user32.GetCursorPos(ctypes.byref(point)):
        raise ctypes.WinError(ctypes.get_last_error())
    return point.x, point.y


def nudge_mouse():
    """Move one pixel right, then back. Counts as real mouse input."""
    user32.mouse_event(MOUSEEVENTF_MOVE, 1, 0, 0, 0)
    time.sleep(0.05)
    user32.mouse_event(MOUSEEVENTF_MOVE, -1, 0, 0, 0)


def main():
    parser = argparse.ArgumentParser(description="Nudge the mouse so Windows stays awake.")
    parser.add_argument(
        "--interval",
        type=int,
        default=60,
        help="Seconds between nudges while the mouse is idle (default: 60)",
    )
    args = parser.parse_args()
    interval = max(1, args.interval)

    print("Nudging the mouse every %s seconds while it is idle." % interval)
    print("Press Ctrl+C to stop.")

    last = cursor_position()
    try:
        while True:
            time.sleep(interval)
            current = cursor_position()
            if current == last:
                nudge_mouse()
                last = cursor_position()
                print(time.strftime("%H:%M:%S"), "nudged the mouse")
            else:
                last = current
                print(time.strftime("%H:%M:%S"), "mouse in use, left it alone")
    except KeyboardInterrupt:
        print()
        print("Stopped.")


if __name__ == "__main__":
    main()
