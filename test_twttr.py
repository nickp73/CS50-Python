from twttr import shorten


def test_lowercase():
    assert shorten("instagram") == "nstgrm"
    assert shorten("hello world") == "hll wrld"


def test_uppercase():
    assert shorten("INSTAGRAM") == "NSTGRM"
    assert shorten("AEIOU") == ""


def test_mixed_case():
    assert shorten("ApPlE") == "pPl"


def test_numbers_and_punctuation():
    assert shorten("CS50!") == "CS50!"
    assert shorten("CS50 Programming with Python") == "CS50 Prgrmmng wth Pythn"


def test_edge_cases():
    assert shorten("") == ""
    assert shorten("rhythm") == "rhythm"
    assert shorten("12345") == "12345"