import pytest


@pytest.fixture
def sample_gdp_data():
    test_data = {
        'Spain': [100.60, 200, 300],
        'Mexico': [50, 50, 50, 50]
    }
    return test_data