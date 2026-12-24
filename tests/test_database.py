from praktikum.database import Database


class TestDatabase:

    def test_available_buns(self):
        database = Database()
        buns = database.available_buns()

        assert len(buns) == 3
        assert [bun.get_name() for bun in buns] == [
            "black bun", "white bun", "red bun"
        ]
        assert [bun.get_price() for bun in buns] == [
            100, 200, 300
        ]

    def test_available_ingredients(self):
        database = Database()
        ingredients = database.available_ingredients()

        assert len(ingredients) == 6
        assert [ingredient.get_name() for ingredient in ingredients] == [
            "hot sauce", "sour cream", "chili sauce",
            "cutlet", "dinosaur", "sausage"
        ]
        assert [ingredient.get_type() for ingredient in ingredients] == [
            "SAUCE", "SAUCE", "SAUCE",
            "FILLING", "FILLING", "FILLING"
        ]
        assert [ingredient.get_price() for ingredient in ingredients] == [
            100, 200, 300, 100, 200, 300
        ]