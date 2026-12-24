import runpy


def test_main(capsys):
    runpy.run_module(
        "praktikum.praktikum",
        run_name="__main__"
    )

    result = capsys.readouterr()

    expected = (
        "(==== black bun ====)\n"
        "= sauce sour cream =\n"
        "= filling cutlet =\n"
        "= filling dinosaur =\n"
        "(==== black bun ====)\n\n"
        "Price: 700\n"
    )

    assert result.out == expected