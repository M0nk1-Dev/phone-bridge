from PySide6.QtCore import QLocale

TRANSLATIONS: dict[str, dict[str, str]] = {
    "pt": {
        "wake_up": "Desbloquear",
        "sleep": "Bloquear",
        "home": "Início",
        "back": "Voltar",
        "volume_up": "Aumentar volume",
        "volume_down": "Diminuir volume",
        "brightness": "Brilho",
        "exit": "Sair",
        "scrcpy": "Controlar celular",
        "connected": "Conectado",
        "disconnected": "Desconectado",
        "checking": "Verificando",
    },
    "en": {
        "wake_up": "Wake Up",
        "sleep": "Sleep",
        "home": "Home",
        "back": "Back",
        "volume_up": "Volume Up",
        "volume_down": "Volume Down",
        "brightness": "Brightness",
        "exit": "Exit",
        "scrcpy": "Control device",
        "connected": "Connected",
        "disconnected": "Disconnected",
        "checking": "Checking...",
    },
}


def get_language() -> str:
    for locale in QLocale.system().uiLanguages():
        language = locale.split("-")[0]

        if language in TRANSLATIONS:
            return language

    return "en"


LANGUAGE: str = get_language()


def translate(key: str) -> str:
    return TRANSLATIONS.get(LANGUAGE, TRANSLATIONS["en"]).get(key, key)
