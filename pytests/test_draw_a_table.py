from main import draw_a_table


def test_draw_a_table(capsys):
    """Тест отрисовки таблицы."""
    test_data = {'Spain': 20000.0, 'Mexico': 15000.0}
    draw_a_table(test_data, 'gdp', 'Country')

    captured = capsys.readouterr()

    assert 'Spain' in captured.out, (
        f"Страна 'Spain' не найдена в выводе. Вывод:\n{captured.out}"
    )
    assert 'Mexico' in captured.out, (
        f"Страна 'Mexico' не найдена в выводе. Вывод:\n{captured.out}"
    )
    assert 'gdp' in captured.out, (
        f"Заголовок 'gdp' не найден в выводе. Вывод:\n{captured.out}"
    )
    assert 'Country' in captured.out, (
        f"Заголовок 'Country' не найден в выводе. Вывод:\n{captured.out}"
    )
