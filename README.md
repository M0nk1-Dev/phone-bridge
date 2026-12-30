# PhoneBridge

English | [Português](README.pt-BR.md)

PhoneBridge is a small Windows tray app that lets you control your Android phone without having to pick it up.

I built it to keep a few common ADB commands within reach and make it easier to launch scrcpy whenever I need it.

## What you can do

- Check if your phone is connected
- Turn the screen on or off
- Adjust brightness and volume
- Go back or return to the home screen
- Open scrcpy to mirror your phone's screen

## Requirements

- Windows
- Python 3.13+
- [uv](https://docs.astral.sh/uv/)
- [ADB](https://developer.android.com/tools/releases/platform-tools)
- [scrcpy](https://github.com/Genymobile/scrcpy)

Make sure `adb` and `scrcpy` are available in your PATH.

## Getting started

Enable USB debugging on your phone, connect it to your computer and accept the authorization prompt.

You can check the connection by running:

```sh
adb devices
```

From the project directory, install the dependencies and run the app:

```sh
uv sync
uv run python -m phone_bridge.main
```

Look for the PhoneBridge icon in the system tray.

## Start with Windows

Run `install-startup.bat` once to start PhoneBridge automatically when you sign in.

The script creates a shortcut in your Windows Startup folder. If you move the project, just run it again.

To disable it, press `Win + R`, type `shell:startup` and delete the `PhoneBridge.lnk` shortcut.

## Customization

You can change the ADB commands and scrcpy options in [commands.py](src/phone_bridge/commands.py).
