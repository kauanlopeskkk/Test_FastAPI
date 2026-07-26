import pytest

from Task import soma, fatorial


def test_soma():
    assert soma.run(2, 3) == 5


@pytest.mark.parametrize("a, b, esperado", [
    (0, 0, 0),
    (-2, 2, 0),
    (-5, -5, -10),
    (1000000, 1, 1000001),
])
def test_soma_varios_casos(a, b, esperado):
    assert soma.run(a, b) == esperado


def test_fatorial():
    assert fatorial.run(5) == 120


def test_fatorial_de_zero():
    assert fatorial.run(0) == 1


@pytest.mark.parametrize("n, esperado", [
    (1, 1),
    (2, 2),
    (3, 6),
    (6, 720),
])
def test_fatorial_varios_casos(n, esperado):
    assert fatorial.run(n) == esperado


def test_fatorial_negativo_levanta_erro():
    with pytest.raises(ValueError):
        fatorial.run(-1)
