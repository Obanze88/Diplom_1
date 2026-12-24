
from unittest.mock import Mock

import pytest

from praktikum.bun import Bun
from praktikum.burger import Burger
from praktikum.ingredient import Ingredient


class TestBurger:

    @pytest.fixture
    def burger(self):
        return Burger()

    @pytest.fixture
    def bun(self):
        bun = Mock(spec=Bun)
        bun.get_name.return_value = "black bun"
        bun.get_price.return_value = 100
        return bun

    @staticmethod
    def create_ingredient(name, price, ingredient_type="FILLING"):
        ingredient = Mock(spec=Ingredient)
        ingredient.get_name.return_value = name
        ingredient.get_price.return_value = price
        ingredient.get_type.return_value = ingredient_type
        return ingredient

    def test_create_burger(self, burger):
        assert burger.bun is None
        assert burger.ingredients == []

    def test_set_buns(self, burger, bun):
        burger.set_buns(bun)

        assert burger.bun is bun

    def test_add_ingredient(self, burger):
        ingredient = self.create_ingredient("cutlet", 100)

        burger.add_ingredient(ingredient)

        assert burger.ingredients == [ingredient]

    @pytest.mark.parametrize("index, expected", [
        (0, [1, 2]),
        (1, [0, 2]),
        (2, [0, 1]),
    ])
    def test_remove_ingredient(self, burger, index, expected):
        ingredients = [
            self.create_ingredient("cutlet", 100),
            self.create_ingredient("dinosaur", 200),
            self.create_ingredient("sausage", 300),
        ]

        for ingredient in ingredients:
            burger.add_ingredient(ingredient)

        burger.remove_ingredient(index)

        assert burger.ingredients == [
            ingredients[i] for i in expected
        ]

    @pytest.mark.parametrize("index, new_index, expected", [
        (0, 2, [1, 2, 0]),
        (2, 0, [2, 0, 1]),
        (1, 1, [0, 1, 2]),
    ])
    def test_move_ingredient(self, burger, index, new_index, expected):
        ingredients = [
            self.create_ingredient("cutlet", 100),
            self.create_ingredient("dinosaur", 200),
            self.create_ingredient("sausage", 300),
        ]

        for ingredient in ingredients:
            burger.add_ingredient(ingredient)

        burger.move_ingredient(index, new_index)

        assert burger.ingredients == [
            ingredients[i] for i in expected
        ]

    @pytest.mark.parametrize("prices, expected", [
        ([], 200),
        ([100], 300),
        ([100, 200], 500),
        ([100, 200, 300], 800),
    ])
    def test_get_price(self, burger, bun, prices, expected):
        burger.set_buns(bun)

        for price in prices:
            burger.add_ingredient(
                self.create_ingredient("ingredient", price)
            )

        assert burger.get_price() == expected

    def test_get_receipt(self, burger, bun):
        burger.set_buns(bun)
        burger.add_ingredient(
            self.create_ingredient("hot sauce", 100, "SAUCE")
        )
        burger.add_ingredient(
            self.create_ingredient("cutlet", 100, "FILLING")
        )

        expected_receipt = (
            "(==== black bun ====)\n"
            "= sauce hot sauce =\n"
            "= filling cutlet =\n"
            "(==== black bun ====)\n\n"
            "Price: 400"
        )

        assert burger.get_receipt() == expected_receipt
