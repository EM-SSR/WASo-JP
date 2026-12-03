from calc import add, safe_div


def test_add():
    assert add(2, 3) == 5


def test_div():
    assert safe_div(6, 3) == 2
