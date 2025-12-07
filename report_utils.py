import csv
from abc import ABC, abstractmethod
from typing import List, Tuple

from tabulate import tabulate


class Report(ABC):
    """Абстрактный класс отчетов."""

    def __init__(self, data: List[Tuple[int, str, float]], headers: List[str]):
        self.data = data
        self.headers = headers

    @abstractmethod
    def create(self) -> str:
        """Создает отчет."""
        pass

    @abstractmethod
    def save(self, filename: str):
        """Сохраняет отчет в файл."""
        pass


class TableReport(Report):
    """Класс табличных отчетов."""

    def __init__(
        self,
        data: List[Tuple[int, str, float]],
        headers: List[str],
        tablefmt: str = "grid",
        floatfmt: str = ".2f"
    ):
        super().__init__(data, headers)
        self.tablefmt = tablefmt
        self.floatfmt = floatfmt

    def create(self) -> str:
        """Создает табличный отчет."""
        print(self.data)
        return tabulate(
            tabular_data=self.data,
            headers=self.headers,
            tablefmt=self.tablefmt,
            floatfmt=self.floatfmt
        )

    def save(self, filename: str):
        """Сохраняет табличный отчет в CSV."""
        with open(filename, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(self.headers)
            writer.writerows(self.data)
