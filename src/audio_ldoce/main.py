from anki.notes import Note
from aqt import mw
from aqt.qt import QAction, QInputDialog

from .ldoce_client import LDOCEClient
from .text_to_audio_converter import convert_text_to_audio


def setup_anki_model(model_name: str, card_name: str):
    col = mw.col
    if col:
        model = col.models.by_name(model_name)

        if not model:
            model = col.models.new(model_name)

            field_front = col.models.new_field("Front")
            col.models.add_field(model, field_front)

            field_back = col.models.new_field("Back")
            col.models.add_field(model, field_back)

            model["tmpls"] = [
                {
                    "name": card_name,
                    "qfmt": "{{Front}}",
                    "afmt": "{{FrontSide}}<hr id=answer>{{Back}}",
                }
            ]

            col.models.add(model)
        else:
            # Update model
            # model["tmpls"] = [
            #     {"name": card_name, "qfmt": "{{Front}}", "afmt": "{{FrontSide}}<hr id=answer>{{Back}}"}
            # ]
            # col.models.save(model)
            pass
        return model
    return None


def create_card(word: str, audio_filename: str) -> None:
    col = mw.col
    model = setup_anki_model("English_Listening", "Listen & Type")

    if col and model:
        note = Note(col, model)

        note["Front"] = f"[sound:{audio_filename}]"
        note["Back"] = word

        query = f'"Front:[sound:{audio_filename}]" "Back:{word}"'

        duplicate_notes = col.find_notes(query)

        if duplicate_notes:
            pass
        else:
            deck_id = col.decks.current()["id"]

            col.add_note(note, deck_id)
            mw.reset()


def add_cards():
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
                cm = client.download_audio(audio)
            else:
                cm = convert_text_to_audio(text, "en")
            with cm as audio_file:
                if mw.col:
                    media = mw.col.media
                    filename = media.add_file(audio_file.as_posix())
                    create_card(text, filename)


def main():
    action = QAction("Add cards", mw)
    action.triggered.connect(add_cards)
    mw.form.menuTools.addAction(action)
