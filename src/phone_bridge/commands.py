COMMANDS: dict[str, list[str]] = {
    "wake_up": ["shell", "input keyevent 224 && wm dismiss-keyguard"],
    "sleep": ["shell", "input", "keyevent", "223"],
    "home": ["shell", "input", "keyevent", "3"],
    "back": ["shell", "input", "keyevent", "4"],
    "volume_up": ["shell", "input", "keyevent", "24"],
    "volume_down": ["shell", "input", "keyevent", "25"],
}

SCRCPY_ARGS: list[str] = [
    "--encoder=OMX.google.h264.encoder",
    "-m",
    "640",
    "-b",
    "2M",
    "--max-fps=30",
]
