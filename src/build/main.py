from pathlib import Path
from subprocess import run


def main() -> None:
    cwd = Path(__file__).parents[1] / "audio_ldoce"
    run("zip -r ../audio_ldoce.ankiaddon *", cwd=cwd.as_posix(), shell=True)
