from audio_ldoce.importer import googletrans


async def translate_text(text: str):
    """
    :param text:
    :return:
    """
    async with googletrans.Translator() as translator:
        result = await translator.translate(text, dest="vi", src="en")
        return result
