import hashlib
import pickle
import shelve
import time

import requests


def main():
    with shelve.open("tophits") as db:
        while True:
            response = requests.get(
                "https://api.audioaddict.com/v1/radiotunes/currently_playing"
            )
            for item in response.json():
                if item.get("channel_key") == "tophits":
                    track = item.get("track")
                    display_artist = track.get("display_artist")
                    display_title = track.get("display_title")
                    key = hashlib.sha256(
                        pickle.dumps((display_title, display_artist))
                    ).hexdigest()

                    if key not in db:
                        db[key] = (display_title, display_artist)
                        print(track)
            time.sleep(60)


if __name__ == "__main__":
    main()
