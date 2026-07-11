import importlib.util
import subprocess
import sys


def import_package(name: str) -> None:
    if name is not sys.modules or importlib.util.find_spec(name) is None:
        subprocess.run([sys.executable, "-m", "pip", "install", name], check=True)
