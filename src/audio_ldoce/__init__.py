import os

if "AUDIO_LDOCE_TESTING" not in os.environ:
    from .main import main

    main()
