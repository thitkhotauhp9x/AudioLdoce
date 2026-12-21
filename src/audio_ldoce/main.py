from pathlib import Path

from anki.notes import Note
from aqt import mw

# Anki re-exports Qt symbols dynamically; Pylint cannot resolve these imports.
# pylint: disable=no-name-in-module
from aqt.qt import QAction
from PyQt6.QtWidgets import (
    QCheckBox,
    QDialog,
    QLabel,
    QLineEdit,
    QListWidget,
    QPushButton,
    QVBoxLayout,
)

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
            #     {
            #         "name": card_name,
            #         "qfmt": "{{Front}}",
            #         "afmt": "{{FrontSide}}<hr id=answer>{{Back}}",
            #     }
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
        query = f'note:"English_Listening" "Front:[sound:{audio_filename}]"'

        duplicate_notes = col.find_notes(query)

        if duplicate_notes:
            pass
        else:
            deck_id = col.decks.current()["id"]

            col.add_note(note, deck_id)
            # mw.reset()


def add_cards():
    dialog = QDialog(mw)
    dialog.setWindowTitle("Add tests")
    word_label = QLabel("Word:", dialog)
    word_input = QLineEdit(dialog)
    option = QCheckBox(
        "Tạo audio cho những câu không lấy được audio",
        dialog,
    )
    submit_button = QPushButton("Xác nhận", dialog)
    result_label = QLabel("Danh sách thẻ đã thêm:", dialog)
    result_list = QListWidget(dialog)

    def on_submit():
        word = word_input.text().strip()
        is_create_audio = option.isChecked()

        client = LDOCEClient()
        examples = client.get_examples(word.strip())

        result_list.clear()
        for example in examples:
            text = example["text"]
            audio = example["audio"]

            if text:
                if audio:
                    with client.download_audio(audio) as audio_file:
                        if mw.col:
                            result_list.addItem(f"{text.strip()}")
                            media = mw.col.media
                            filename = media.add_file(audio_file.as_posix())
                            create_card(text, filename)
                            mw.reset()
                elif is_create_audio:
                    with convert_text_to_audio(text, "en") as audio_file:
                        if mw.col and isinstance(audio_file, Path):
                            result_list.addItem(f"{text.strip()}")
                            media = mw.col.media
                            filename = media.add_file(audio_file.as_posix())
                            create_card(text, filename)
                            mw.reset()
                else:
                    pass

    submit_button.clicked.connect(on_submit)

    layout = QVBoxLayout(dialog)
    layout.addWidget(word_label)
    layout.addWidget(word_input)
    layout.addWidget(option)
    layout.addWidget(submit_button)
    layout.addWidget(result_label)
    layout.addWidget(result_list)

    dialog.exec()


def main():
    action = QAction("Add cards", mw)
    action.triggered.connect(add_cards)
    mw.form.menuTools.addAction(action)
