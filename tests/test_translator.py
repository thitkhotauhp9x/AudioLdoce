import pytest
from googletrans.models import Translated

from audio_ldoce.translator import translate_text


@pytest.mark.asyncio
async def test_translate_en_to_vi() -> None:
    result: Translated = await translate_text("They know this is just another fad.")
    assert result.text == "Họ biết đây chỉ là một mốt nhất thời khác."
