from audio_ldoce.package_manager import import_package


def test_import_existed_package() -> None:
    import_package("itertools")


def test_import_not_existed_package() -> None:
    import_package("pandas")
