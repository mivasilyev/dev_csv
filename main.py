"""Принимаем csv-файлы с данными о разработчиках, создаем отчеты."""
import argparse

from data_processing import process_performance, process_skills  # noqa: F401
from file_utils import csv_files_to_objects
from report_utils import TableReport
from validation import validate_file, validate_report_file


def parse_arguments():
    """Определение аргументов команды."""
    arg_parser = argparse.ArgumentParser(
        description='Принимаем названия файлов с данными и вывода.'
    )
    arg_parser.add_argument(
        '--files',
        nargs='+',
        required=True,
        type=validate_file,
        help='Список входных CSV-файлов',
    )
    arg_parser.add_argument(
        '--report',
        required=True,
        type=validate_report_file,
        help='Путь к выходному файлу отчета',
    )
    arg_parser.add_argument(
        '--format',
        choices=['csv'],
        default='csv',
        help='Формат выходного файла',
    )
    return arg_parser.parse_args()


def main():
    """Запуск основной части."""
    try:
        args = parse_arguments()
    except SystemExit as e:
        print(f'Ошибка при парсинге аргументов: {e}')

    engineers = csv_files_to_objects(args.files)

    # Здесь переключаем по каким данным какие отчеты формируются:
    # 'position' или 'team' для переключения между параметрами агрегирования
    # в отчете performance.
    param = 'position'

    # Если отчет о производительности, то вызываем process_performance.
    sorted_result, key_title, value_title = process_performance(
        engineers, param
    )
    # Если отчет о количестве сотрудников, владеющих технологией, то вызываем
    # process_skills.
    # sorted_result, key_title, value_title = process_skills(engineers)

    table_data = [
        (index, el, sorted_result[el])
        for index, el in enumerate(sorted_result, start=1)
    ]
    headers = ['№', key_title, value_title]

    report = TableReport(table_data, headers)
    print(report.create())
    report.save(args.report)


if __name__ == '__main__':
    main()
