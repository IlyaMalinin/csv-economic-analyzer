from main import calculation_of_average, distribution_action


def test_distribution_action(sample_gdp_data):
    """Тест для функции distribution_action."""
    result1 = distribution_action(sample_gdp_data, 'average')
    result2 = calculation_of_average(sample_gdp_data)
    assert result1 == result2, (
        "distribution_action должен возвращать тот же результат, "
        "что и calculation_of_average")