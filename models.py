"""Модели данных."""
from typing import List


class Position:
    """Класс должности."""

    def __init__(self, name: str):
        self.name = name


class Team:
    """Класс команды."""

    def __init__(self, name: str):
        self.name = name


class Skill:
    """Класс скилла."""

    def __init__(self, name: str):
        self.name = name


class Engineer:
    """Класс инженера."""

    def __init__(
        self,
        name: str,
        position: Position,
        completed_tasks: int,
        performance: float,
        skills: List[Skill],
        team: Team,
        experience_years: int,
    ):
        self.name = name
        self.position = position
        self.competed_tasks = completed_tasks
        self.performance = performance
        self.skills = skills
        self.team = team
        self.experience_years = experience_years
