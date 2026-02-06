import os
import csv

from main import data_extraction


class TestDataExtraction:
    """Тесты для функции data_extraction."""

    def setup_method(self):
        """Подготовка перед каждым тестом."""
        self.files_to_cleanup = []

    def teardown_method(self):
        """Очистка после каждого теста."""
        for filename in self.files_to_cleanup:
            if os.path.exists(filename):
                os.remove(filename)

    def _create_test_file(self, filename, data):
        """Создает тестовый CSV файл."""
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            csv.writer(f).writerows(data)
        self.files_to_cleanup.append(filename)

    def test_single_file(self):
        """Извлекаем данные из одного файла."""
        self._create_test_file('test_gdp.csv', [
            ['country', 'gdp', 'year'],
            ['Spain', '20000', '2023'],
            ['Mexico', '15000', '2023']
        ])

        result = data_extraction(['test_gdp.csv'], 'gdp', 'country')

        assert isinstance(result, dict), "Результат должен быть словарем"
        assert 'Spain' in result, "Должна быть страна Spain"
        assert 'Mexico' in result, "Должна быть страна Mexico"
        assert result['Spain'] == [20000.0], (
            f"Ожидалось [20000.0], получено {result['Spain']}")
        assert result['Mexico'] == [15000.0], (
            f"Ожидалось [15000.0], получено {result['Mexico']}")

    def test_multiple_files(self):
        """Извлекаем данные из нескольких файлов."""
        self._create_test_file('test1.csv', [
            ['country', 'gdp'],
            ['Spain', '20000'],
            ['Mexico', '15000']
        ])

        self._create_test_file('test2.csv', [
            ['country', 'gdp'],
            ['Spain', '21000'],
            ['Mexico', '16000']
        ])

        result = data_extraction(['test1.csv', 'test2.csv'], 'gdp', 'country')

        assert len(result['Spain']) == 2, (
            f"Для Spain должно быть 2 значения, получено {
                len(result['Spain'])}"
            )
        assert len(result['Mexico']) == 2, (
            f"Для Mexico должно быть 2 значения, получено {
                len(result['Mexico'])}"
            )

    def test_extraction_by_year(self):
        """Извлечение данных с группировкой по году."""
        self._create_test_file('test_years.csv', [
            ['country', 'gdp', 'year'],
            ['Spain', '20000', '2023'],
            ['Spain', '19000', '2022'],
            ['Mexico', '15000', '2023'],
            ['Mexico', '14000', '2022']
        ])

        result = data_extraction(['test_years.csv'], 'gdp', 'year')

        assert '2023' in result, "Должен быть 2023 год"
        assert '2022' in result, "Должен быть 2022 год"
        assert len(result['2023']) == 2, (
            "В 2023 году должно быть 2 значения ВВП")
        assert len(result['2022']) == 2, (
            "В 2022 году должно быть 2 значения ВВП")
        assert 20000.0 in result['2023'], (
            "ВВП Spain за 2023 должен быть в данных")
        assert 15000.0 in result['2023'], (
            "ВВП Mexico за 2023 должен быть в данных")

    def test_extraction_different_columns(self):
        """Извлечение данных по другим колонкам (не только gdp)."""
        self._create_test_file('test_unemployment.csv', [
            ['country', 'unemployment', 'year'],
            ['Spain', '12.5', '2023'],
            ['Spain', '13.0', '2022'],
            ['Mexico', '3.5', '2023'],
            ['Mexico', '3.7', '2022']
        ])
        result = data_extraction(
            ['test_unemployment.csv'], 'unemployment', 'country'
        )

        assert 'Spain' in result, "Должна быть страна Spain"
        assert 'Mexico' in result, "Должна быть страна Mexico"
        assert result['Spain'] == [12.5, 13.0], (
            f"Ожидалось [12.5, 13.0], получено {result['Spain']}")
        assert result['Mexico'] == [3.5, 3.7], (
            f"Ожидалось [3.5, 3.7], получено {result['Mexico']}")

    def test_sorting_by_year_extraction(self):
        """Проверка что данные правильно группируются по году и сортируются."""
        self._create_test_file('test_years_sorted.csv', [
            ['country', 'gdp', 'year'],
            ['Spain', '10000', '2021'],
            ['Spain', '15000', '2022'],
            ['Spain', '20000', '2023'],
            ['Mexico', '5000', '2021'],
            ['Mexico', '7500', '2022'],
            ['Mexico', '10000', '2023']
        ])

        result = data_extraction(['test_years_sorted.csv'], 'gdp', 'country')

        assert result['Spain'] == [10000.0, 15000.0, 20000.0], (
            f"Для Spain ожидалось [10000, 15000, 20000], получено {
                result['Spain']}"
            )
        assert result['Mexico'] == [5000.0, 7500.0, 10000.0], (
            f"Для Mexico ожидалось [5000, 7500, 10000], получено {
                result['Mexico']}"
            )
