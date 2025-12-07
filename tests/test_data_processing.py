from typing import Dict, List

import pytest

from data_processing import process_performance, process_skills, sort_data_dict
from models import Engineer


@pytest.mark.parametrize(
    'input_data, expected_output',
    [
        (
            {'a': 3.3, 'b': 1.1, 'c': 2.2},
            {'a': 3.3, 'c': 2.2, 'b': 1.1}
        ),
    ]
)
def test_sort_data_dict(
    input_data: Dict[str, float | int],
    expected_output: Dict[str, float | int],
) -> None:
    """Тест сортировки словаря."""
    sorted_data = sort_data_dict(input_data)
    assert isinstance(sorted_data, dict)
    assert set(sorted_data.keys()) == set(expected_output.keys())
    values = list(sorted_data.values())
    assert all(values[i] >= values[i+1] for i in range(len(values)-1))


@pytest.mark.parametrize(
    'param, expected_avg_dict',
    [
        (
            'position',
            {
                'Backend Developer': round((4.6 + 4.8) / 2, 2),
                'Frontend Developer': 4.6,
            }
        ),
        (
            'team',
            {
                'Backend': 4.6,
                'API Team': round((4.8 + 4.6), 2) / 2,
            }
        )
    ]
)
def test_process_performance(
    param: str,
    expected_avg_dict: Dict[str, float],
    test_engineers: List[Engineer],
) -> None:
    result, param_result, metric = process_performance(test_engineers, param)
    assert param_result == param
    assert metric == 'performance'
    sorted_expected = dict(
        sorted(expected_avg_dict.items(), key=lambda x: x[1], reverse=True)
    )
    assert result == sorted_expected


def test_process_skills(test_engineers: List[Engineer]) -> None:
    result, metric_type, metric = process_skills(test_engineers)
    expected_result = {
        'Swift': 3,
        'Redis': 2,
        'JavaScript': 1,
        'Kotlin': 1,
        'Spring Boot': 1,
    }
    sorted_expected = dict(
        sorted(expected_result.items(), key=lambda x: x[1], reverse=True)
    )
    assert result == sorted_expected
    assert metric_type == 'skill'
    assert metric == 'engineers'
