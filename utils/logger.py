import datetime

try:
    from colorama import Fore, Style, init
    init(autoreset=True)
    _COLOR = True
except ImportError:
    _COLOR = False


def _ts() -> str:
    return datetime.datetime.now().strftime("%H:%M:%S")


def info(msg: str):
    prefix = f"{Fore.CYAN}[INFO]{Style.RESET_ALL}" if _COLOR else "[INFO]"
    print(f"{prefix} {_ts()} {msg}")


def success(msg: str):
    prefix = f"{Fore.GREEN}[OK  ]{Style.RESET_ALL}" if _COLOR else "[OK  ]"
    print(f"{prefix} {_ts()} {msg}")


def warn(msg: str):
    prefix = f"{Fore.YELLOW}[WARN]{Style.RESET_ALL}" if _COLOR else "[WARN]"
    print(f"{prefix} {_ts()} {msg}")


def error(msg: str):
    prefix = f"{Fore.RED}[ERR ]{Style.RESET_ALL}" if _COLOR else "[ERR ]"
    print(f"{prefix} {_ts()} {msg}")
