import pytest

from praktikum.bun import Bun


class TestBun:

    @pytest.mark.parametrize("name, price", [
        ("black bun", 100),
        ("white bun", 200),
        ("red bun", 300),
    ])
    def test_get_name(self, name, price):
        bun = Bun(name, price)

        assert bun.get_name() == name

    @pytest.mark.parametrize("price", [100, 200, 300])
    def test_get_price(self, price):
        bun = Bun("bun", price)

        assert bun.get_price() == price