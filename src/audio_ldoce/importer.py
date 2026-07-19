import importlib
import importlib.metadata
import importlib.util
import site
import sys
from subprocess import run

site.addsitedir("./vendor")


def install_packages(packages: list[str]) -> None:
    distributions = importlib.metadata.distributions()
    installed_packages = {dist.metadata["Name"] for dist in distributions}
    for package in packages:
        if package not in installed_packages:
            run(
                [sys.executable, "-m", "pip", "install", package, "-t", "./vendor/"],
                check=True,
            )


install_packages(["requests", "beautifulsoup4", "gTTS", "googletrans"])

requests = importlib.import_module("requests")
bs4 = importlib.import_module("bs4")
gtts = importlib.import_module("gtts")
googletrans = importlib.import_module("googletrans")
