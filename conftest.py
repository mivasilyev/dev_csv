# flake8: noqa: E501
from typing import List, Tuple

import pytest

from models import Engineer, Position, Skill, Team

TEST_DATA = [
    'name,position,completed_tasks,performance,skills,team,experience_years',
    'David Chen,Mobile Developer,36,4.6,"Swift, Kotlin, React Native, iOS",Mobile Team,3',
    'Elena Popova,Backend Developer,43,4.8,"Java, Spring Boot, MySQL, Redis",API Team,4',
    'Olga Kuznetsova,Frontend Developer,42,4.6,"Vue.js, JavaScript, Webpack, Sass",Web Team,3',
]


@pytest.fixture
def mock_income_file() -> str:
    """Мокируем файл для теста."""
    return '\n'.join(TEST_DATA)


@pytest.fixture
def mock_income_file_empty() -> str:
    """Мокируем пустой файл для теста."""
    return ''


@pytest.fixture
def test_engineers() -> List[Engineer]:
    """Мокируем инженеров для тестов."""
    return [
        Engineer(
            name='David Chen',
            position=Position(name='Backend Developer'),
            completed_tasks=36,
            performance=4.6,
            skills=[
                Skill(name='Swift'),
                Skill(name='Kotlin'),
            ],
            team=Team(name='Backend'),
            experience_years=3,
        ),
        Engineer(
            name='Elena Popova',
            position=Position(name='Backend Developer'),
            completed_tasks=43,
            performance=4.8,
            skills=[
                Skill(name='Swift'),
                Skill(name='Spring Boot'),
                Skill(name='Redis'),
            ],
            team=Team(name='API Team'),
            experience_years=4,
        ),
        Engineer(
            name='Olga Kuznetsova',
            position=Position(name='Frontend Developer'),
            completed_tasks=42,
            performance=4.6,
            skills=[
                Skill(name='Swift'),
                Skill(name='JavaScript'),
                Skill(name='Redis'),
            ],
            team=Team(name='API Team'),
            experience_years=3,
        ),
    ]


@pytest.fixture
def report_data() -> Tuple[List[Tuple[int, str, float]], List[str]]:
    """Данные для тестирования формирования отчета."""
    return [
        (1, 'Backend Developer', 4.83),
        (2, 'DevOps Engineer', 4.8),
        (3, 'Data Engineer', 4.7),
    ], ['№', 'position', 'performance']
