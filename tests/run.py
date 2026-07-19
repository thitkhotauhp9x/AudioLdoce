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

    print(installed_packages)
    for package in packages:
        if package not in installed_packages:
            run(
                [sys.executable, "-m", "pip", "install", package, "-t", "./vendor/"],
                check=True,
            )


def main():
    install_packages(["requests", "beautifulsoup4", "gTTS"])
    text_to_audio("hello", "en", "output.mp3")


def text_to_audio(text: str, lang: str, output_path: str) -> None:
    gtts = importlib.import_module("gtts")
    tts_audio = gtts.gTTS(text=text, lang=lang, slow=False)
    tts_audio.save(output_path)


if __name__ == "__main__":
    main()
