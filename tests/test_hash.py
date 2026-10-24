import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory


def test_1():
    with TemporaryDirectory() as tmpdir:
        text = "An explanatory leaflet is available from tax offices."
        digest = hashlib.blake2b(text.encode("utf-8"), digest_size=16).hexdigest()
        audio_file = Path(tmpdir) / f"{digest}.mp3"
        print(audio_file)
    # [sound:1a652a88aa4535dc0c83c138adec5812-964d2f750458ae91c839a851206119d719039ccf.mp3]
    print(digest)
