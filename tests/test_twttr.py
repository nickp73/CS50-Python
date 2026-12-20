from twttr import shorten



def test_shorten():
    assert shorten("hello") == "hll"
    assert shorten("world") == "wrld"
    assert shorten("AEIOU") == ""
    assert shorten("Python") == "Pythn"
    assert shorten("CS50") == "CS50"
    assert shorten("Hello, World!") == "Hll, Wrld!"