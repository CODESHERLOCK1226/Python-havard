import pytest
from Calculator import square

def test_positive():
    assert square(3)==9
    assert square(4)==16
def test_negative():
    assert square(-3)==9
    assert square(-4)==16
def test_zero():
    assert square(0)==0

def test_char():
    with pytest.raises(TypeError):
        square("aniket")
