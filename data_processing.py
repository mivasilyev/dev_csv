"""Обработка данных."""
from typing import Any, Dict, List

from models import Engineer


def sort_data_dict(data_dict: Dict[str, Any]) -> Dict[str, Any]:
    """Обратная сортировка словаря данных по значению."""
    return dict(
        sorted(
            data_dict.items(), key=lambda item: item[1], reverse=True
        )
    )


def process_performance(
    engineers, param: str
) -> tuple[dict[str, float], str, str]:
    """Подсчет производительности."""
    aggr_dict: Dict[str, List[float]] = {}
    avg_dict: Dict[str, float] = {}

    for engineer in engineers:
        param_dict = {
            'position': engineer.position.name,
            'team': engineer.team.name,
        }
        if param_dict[param] not in aggr_dict:
            aggr_dict[param_dict[param]] = []
        aggr_dict[param_dict[param]].append(engineer.performance)
    for key, value in aggr_dict.items():
        avg_dict[key] = round(sum(value) / len(value), 2)
    return sort_data_dict(avg_dict), param, 'performance'


def process_skills(
    engineers: List[Engineer],
) -> tuple[dict[str, int], str, str]:
    """Подсчет сотрудников со скиллом."""
    aggr_dict: Dict[str, List[str]] = {}
    count_dict: Dict[str, int] = {}
    for engineer in engineers:
        for skill in engineer.skills:
            if skill.name not in aggr_dict:
                aggr_dict[skill.name] = []
            aggr_dict[skill.name].append(engineer.name)
    for el in aggr_dict:
        if el not in count_dict:
            count_dict[el] = len(aggr_dict[el])
    return sort_data_dict(count_dict), 'skill', 'engineers'
