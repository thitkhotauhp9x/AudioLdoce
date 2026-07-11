import subprocess
import sys


def main():
    subprocess.run(
        [sys.executable, "-m", "pip", "install", "requests", "-t", "vendor/"],
        check=True,
    )

    subprocess.run(
        [sys.executable, "-m", "pip", "install", "beautifulsoup4", "-t", "vendor/"],
        check=True,
    )


if __name__ == "__main__":
    main()
