from main import calculation_of_average


class TestCalculationOfAverage:
    """Тесты для функции calculation_of_average."""

    def test_with_sample_data(self, sample_gdp_data):
        """Основной тест с нормальными данными."""
        result = calculation_of_average(sample_gdp_data)
        assert isinstance(result, dict), "Функция должна возвращать словарь"
        assert 'Spain' in result, "Страна 'Spain' должна быть в результате"
        assert 'Mexico' in result, "Страна 'Mexico' должна быть в результате"
        assert result['Spain'] == 200.20, (
            f"Ожидалось 200.20, получено {result['Spain']}")
        assert result['Mexico'] == 50.0, (
            f"Ожидалось 50.0, получено {result['Mexico']}")
        assert len(result) == 2, f"Ожидалось 2 страны, получено {len(result)}"

    def test_empty_dict(self):
        """Пустой словарь."""
        result = calculation_of_average({})
        assert result == {}, "Пустой словарь должен возвращать пустой словарь"

    def test_single_value(self):
        """Одно значение."""
        result = calculation_of_average({'USA': [20000]})
        assert result['USA'] == 20000.0, (
            f"Ожидалось 20000.0, получено {result['USA']}")

    def test_negative_values(self):
        """Отрицательные значения."""
        result = calculation_of_average({'Country': [-100, -200, -300]})
        assert result['Country'] == -200.0, (
            f"Ожидалось -200.0, получено {result['Country']}")

    def test_zero_values(self):
        """Нулевые значения."""
        result = calculation_of_average({'Country': [0, 0, 0]})
        assert result['Country'] == 0.0, (
            f"Ожидалось 0.0, получено {result['Country']}")

    def test_sorting_order(self):
        """Проверка правильности сортировки по убыванию."""
        result = calculation_of_average({
            'Low': [100],
            'High': [1000],
            'Medium': [500]
        })
        countries = list(result.keys())
        assert countries == ['High', 'Medium', 'Low'], (
            f"Ожидалась сортировка по убыванию, получено {countries}"
        )
