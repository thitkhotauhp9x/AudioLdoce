import pytest

from audio_ldoce.ldoce_client import LDOCEClient


@pytest.fixture(scope="session")
def ldoce_client() -> LDOCEClient:
    return LDOCEClient()


def test_get_examples(ldoce_client: LDOCEClient) -> None:
    examples = ldoce_client.get_examples("abide-by")
    print(examples)
