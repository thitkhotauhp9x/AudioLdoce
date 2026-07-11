import hashlib
import tempfile
from pathlib import Path
from typing import Any


from anki.notes import Note
from aqt import mw
from aqt.qt import QAction, QInputDialog
from aqt.utils import showInfo

# from .package_manager import import_package

# import_package("requests")
# import_package("beautifulsoup4")
# import_package("gTTS")

from .ldoce_client import LDOCEClient
from gtts import gTTS

def get_or_create_model() -> dict[str, Any] | None:
    col = mw.col
    model_name = "My Audio Model"

    if not col:
        return None

    # 1. check tồn tại
    model = col.models.by_name(model_name)
    if model:
        return model

    # 2. tạo mới
    model = col.models.new(model_name)

    # tạo fields
    field_text = col.models.new_field("Text")
    field_audio = col.models.new_field("Audio")

    col.models.add_field(model, field_text)
    col.models.add_field(model, field_audio)

    # tạo template
    template = col.models.new_template("Card 1")

    template["qfmt"] = "{{Audio}}"
    template["afmt"] = "{{FrontSide}}<hr>{{Text}}"

    col.models.add_template(model, template)

    # (optional) style
    model["css"] = """
    .card {
        font-family: arial;
        font-size: 24px;
        text-align: center;
    }
    """

    # save model
    col.models.add(model)

    return model


def create_card(word: str, audio_filename: str):
    col = mw.col

    model = get_or_create_model()
    if col:
        note = Note(col, model)

        note["Text"] = word
        note["Audio"] = f"[sound:{audio_filename}]"

        deck_id = col.decks.current()["id"]

        col.add_note(note, deck_id)
        mw.reset()


def text_to_audio(text: str, lang: str, output_path: str) -> None:
    tts_audio = gTTS(text=text, lang=lang, slow=False)
    tts_audio.save(output_path)


def add_word_with_audio():
    word, ok = QInputDialog.getText(None, "Nhập từ", "Word:")

    if not ok or not word:
        return

    client = LDOCEClient()
    examples = client.get_examples(word.strip())

    for example in examples:
        text = example["text"]
        audio = example["audio"]
        if text:
            if audio:
                showInfo(f"text: {text} - audio: {audio}")
                with client.download_audio(audio) as audio_file:
                    if mw.col:
                        media = mw.col.media
                        filename = media.add_file(audio_file.as_posix())
                        create_card(text, filename)
            else:
                with tempfile.TemporaryDirectory() as tmpdir:
                    audio_file = Path(tmpdir) / f"{hashlib.sha256(text.encode()).hexdigest()}.mp3"
                    text_to_audio(text, "en", audio_file.as_posix())
                    if mw.col:
                        media = mw.col.media
                        filename = media.add_file(audio_file.as_posix())
                        create_card(text, filename)
                pass

def main():
    action = QAction("Add Word (LDOCE Audio)", mw)
    action.triggered.connect(add_word_with_audio)
    mw.form.menuTools.addAction(action)


if __name__ == "__main__":
    main()
