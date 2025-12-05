"""Валидируем входные данные."""
import argparse
from pathlib import Path


def validate_file(file_path: str) -> str:
    """Проверка существования входного файла."""
    path = Path(file_path)
    if not path.is_file():
        raise argparse.ArgumentTypeError(f'Файла {file_path} не существует.')
    if path.suffix.lower() != '.csv':
        raise argparse.ArgumentTypeError(
            f'Файл {file_path} должен иметь расширение .csv.'
        )
    return str(path)


def validate_report_file(file_path: str) -> str:
    """Проверка расширения файла отчета."""
    path = Path(file_path)
    if path.suffix.lower() != '.csv':
        raise argparse.ArgumentTypeError(
            f'Файл отчета {file_path} должен иметь расширение .csv'
        )
    return str(path)
