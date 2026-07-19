import contextlib
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Generator

from audio_ldoce.importer import gtts


@contextlib.contextmanager
def convert_text_to_audio(text: str, lang: str) -> Generator[Path, None, None]:
    with TemporaryDirectory() as tmpdir:
        digest = hashlib.blake2b(text.encode("utf-8"), digest_size=16).hexdigest()
        audio_file = Path(tmpdir) / f"{digest}.mp3"
        tts_audio = gtts.gTTS(text=text, lang=lang, slow=False)
        tts_audio.save(audio_file.as_posix())
        yield audio_file
