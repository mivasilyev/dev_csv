from typing import List, Tuple
from unittest.mock import mock_open, patch

from report_utils import TableReport


def test_table_report_creation(
    report_data: Tuple[List[Tuple[int, str, float]], List[str]]
) -> None:
    """Тестируем создание отчета."""
    test_data, headers = report_data
    report = TableReport(data=test_data, headers=headers)
    table = report.create()
    for count in range(len(headers)):
        assert headers[count] in table
    for count in range(len(test_data)):
        assert str(test_data[count][count]) in table


def test_table_report_save(
    report_data: Tuple[List[Tuple[int, str, float]], List[str]]
) -> None:
    """Тестируем сохранение отчета."""
    test_data, headers = report_data
    report = TableReport(data=test_data, headers=headers)
    with patch('builtins.open', new_callable=mock_open) as mock_file:
        report.save("test.csv")
        mock_file.assert_called_once_with("test.csv", 'w', newline='')
