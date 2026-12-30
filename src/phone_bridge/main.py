import sys
from functools import partial
from pathlib import Path

from PySide6.QtCore import QProcess, Qt, QTimer
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (
    QApplication,
    QLabel,
    QMenu,
    QSlider,
    QSystemTrayIcon,
    QVBoxLayout,
    QWidget,
    QWidgetAction,
)

from .commands import COMMANDS, SCRCPY_ARGS
from .translations import translate


class PhoneBridge(QSystemTrayIcon):
    def __init__(self) -> None:
        super().__init__()

        self.setIcon(QIcon(str(Path(__file__).with_name("icon.png"))))
        self.setToolTip("PhoneBridge")

        self.adb = QProcess(self)
        self.brightness_reader = QProcess(self)
        self.brightness_writer = QProcess(self)

        self.menu = QMenu()

        self.status = self.menu.addAction(f"🟡 {translate('checking')}")
        self.status.setEnabled(False)

        self.menu.addSeparator()

        self.connection_checker = QProcess(self)
        self.connection_checker.finished.connect(self.update_connection)
        self.connection_checker.errorOccurred.connect(self.connection_error)

        self.connection_timer = QTimer(self)
        self.connection_timer.timeout.connect(self.check_connection)
        self.connection_timer.start(5000)

        self.check_connection()

        self.menu.addAction(translate("scrcpy"), self.open_scrcpy)
        self.menu.addSeparator()

        for name in COMMANDS:
            self.menu.addAction(translate(name), partial(self.execute, name))

        self.menu.addSeparator()

        self.brightness_control()

        self.menu.addSeparator()

        self.menu.aboutToShow.connect(self.get_brightness)
        self.brightness_reader.finished.connect(self.update_brightness)

        self.menu.addAction(translate("exit"), QApplication.quit)

        self.setContextMenu(self.menu)
        self.show()

    def check_connection(self) -> None:
        if self.connection_checker.state() == QProcess.ProcessState.NotRunning:
            self.connection_checker.start("adb", ["get-state"])

    def update_connection(
        self, exit_code: int, exit_status: QProcess.ExitStatus
    ) -> None:
        output = self.connection_checker.readAllStandardOutput().trimmed()

        self.set_connection_status(exit_code == 0 and output == b"device")

    def connection_error(self, error: QProcess.ProcessError) -> None:
        self.set_connection_status(False)

    def set_connection_status(self, connected: bool) -> None:
        if connected:
            text = f"🟢 {translate('connected')}"
        else:
            text = f"🔴 {translate('disconnected')}"

        self.status.setText(text)
        self.setToolTip(f"PhoneBridge - {text}")

    def execute(self, name: str, checked: bool = False) -> None:
        if name in COMMANDS:
            self.adb.start("adb", COMMANDS[name])

    def open_scrcpy(self) -> None:
        QProcess.startDetached("scrcpy", SCRCPY_ARGS)

    def brightness_control(self) -> None:
        widget = QWidget()
        layout = QVBoxLayout(widget)

        self.label = QLabel(f"{translate('brightness')}: --%")

        self.slider = QSlider(Qt.Orientation.Horizontal)
        self.slider.setRange(1, 100)
        self.slider.setMinimumWidth(180)
        self.slider.setTracking(False)

        self.slider.sliderMoved.connect(self.show_brightness)
        self.slider.valueChanged.connect(self.set_brightness)

        layout.addWidget(self.label)
        layout.addWidget(self.slider)

        action = QWidgetAction(self.menu)
        action.setDefaultWidget(widget)

        self.menu.addAction(action)

    def show_brightness(self, value: int) -> None:
        self.label.setText(f"{translate('brightness')}: {value}%")

    def set_brightness(self, value: int) -> None:
        self.show_brightness(value)

        brightness = round(value * 255 / 100)
        self.brightness_writer.start(
            "adb",
            [
                "shell",
                "settings put system screen_brightness_mode 0 && ",
                f"settings put system screen_brightness {brightness}",
            ],
        )

    def get_brightness(self) -> None:
        self.brightness_reader.start(
            "adb",
            ["shell", "settings", "get", "system", "screen_brightness"],
        )

    def update_brightness(
        self, exit_code: int, exit_status: QProcess.ExitStatus
    ) -> None:

        output = self.brightness_reader.readAllStandardOutput()

        try:
            brightness = int(output.data())
        except ValueError:
            return

        value = max(1, min(100, round(brightness * 100 / 255)))

        self.slider.blockSignals(True)
        self.slider.setValue(value)
        self.slider.blockSignals(False)

        self.show_brightness(value)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)

    tray = PhoneBridge()

    sys.exit(app.exec())
