from test import hello

def test_default():
    assert hello() == 'hello, world'

def test_argument():
    for name in ["Aniket, David, Ron"]:

        assert hello(name)== f"hello, {name}"