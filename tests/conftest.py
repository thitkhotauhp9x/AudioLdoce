import os


def pytest_configure(config):
    os.environ["AUDIO_LDOCE_TESTING"] = "1"
