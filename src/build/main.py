from pathlib import Path
from subprocess import run


def main() -> None:
    cwd = Path(__file__).parents[1] / "audio_ldoce"
    files = sorted(
        path.name for path in cwd.iterdir() if not path.name.startswith(".")
    )
    run(
        ["zip", "-r", "../audio_ldoce.ankiaddon", *files],
        cwd=cwd,
        check=True,
    )
