import bs4
import requests


def test_word_origin() -> None:

    word = "ordinary"
    response = requests.get(
        f"https://www.oxfordlearnersdictionaries.com/definition/english/{word}"
    )
    soup = bs4.BeautifulSoup(response.content)
    word_origins = soup.select('span[unbox="wordorigin"]')
    text = ""
    for word_origin in word_origins:
        if word_origin:
            text += word_origin.get_text() + "\n"
