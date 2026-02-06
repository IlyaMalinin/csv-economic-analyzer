import sys
from unittest.mock import patch

from main import start


class TestStartFunction:
    """Тесты для функции start."""

    def setup_method(self):
        """Сохранение оригинальных sys.argv"""
        self.original_argv = sys.argv

    def teardown_method(self):
        """Восстановление sys.argv"""
        sys.argv = self.original_argv

    def test_start_without_arguments_shows_help(self, capsys):
        """Тест запуска без аргументов - должен показать справку."""
        sys.argv = ['main.py']

        start()

        captured = capsys.readouterr()
        assert 'Необходимо указать путь' in captured.out, (
            "Должна быть выведена справка при запуске без аргументов"
        )
        assert 'Введите команду следующего вида:' in captured.out, (
            "Должны быть показаны примеры использования"
        )

    def test_start_with_valid_report_config(self):
        """Тест запуска с валидным отчетом - проверяет цепочку вызовов."""
        sys.argv = [
            'main.py', '--files', 'test.csv', '--report', 'average-gdp']

        mock_data = {'Spain': [20000.0]}
        mock_averages = {'Spain': 20000.0}

        with patch('main.data_extraction', return_value=mock_data) \
                as mock_extract, \
             patch('main.distribution_action', return_value=mock_averages) \
                as mock_action, \
             patch('main.draw_a_table') as mock_draw:

            start()

            mock_extract.assert_called_once_with(
                ['test.csv'], 'gdp', 'country')
            mock_action.assert_called_once_with(mock_data, 'average')
            mock_draw.assert_called_once_with(mock_averages, 'gdp', 'country')

    def test_start_with_nonexistent_report_falls_back_to_default(self, capsys):
        """Тест с несуществующим отчетом."""
        sys.argv = [
            'main.py', '--files', 'test.csv', '--report', 'non-report']

        with patch('main.data_extraction') as mock_extract, \
             patch('main.distribution_action'), \
             patch('main.draw_a_table'):

            start()

            captured = capsys.readouterr()

            assert 'Отчет non-report не найден. Используется average-gdp' \
                in captured.out, (
                    "Должно быть сообщение о переходе к отчету по умолчанию"
                )
            mock_extract.assert_called_once_with(
                ['test.csv'], 'gdp', 'country')

    def test_start_without_report_argument(self):
        """Тест запуска без указания --report."""
        sys.argv = ['main.py', '--files', 'test.csv']

        with patch('main.data_extraction') as mock_extract, \
             patch('main.distribution_action'), \
             patch('main.draw_a_table'):

            start()

            mock_extract.assert_called_once_with(
                ['test.csv'], 'gdp', 'country')

    def test_start_with_none_action_in_config(self):
        """Тест когда в конфиге action=None."""

        import main
        original_config = main.REPORT_CONFIG.copy()

        try:
            main.REPORT_CONFIG['no-action-report'] = {
                'value': 'gdp',
                'group_by': 'country',
                'action': None
            }

            sys.argv = [
                'main.py',
                '--files',
                'test.csv',
                '--report',
                'no-action-report'
            ]

            mock_data = {'Spain': [20000.0]}

            with patch('main.data_extraction', return_value=mock_data), \
                 patch('main.distribution_action') as mock_action, \
                 patch('main.draw_a_table') as mock_draw:

                start()

                mock_action.assert_not_called()

                mock_draw.assert_called_once_with(mock_data, 'gdp', 'country')

        finally:

            main.REPORT_CONFIG = original_config
