import sys
from pathlib import Path
from unittest.mock import mock_open, patch

sys.path.insert(0, str(Path(__file__).parent.parent))

from file_utils import csv_files_to_objects


def test_csv_files_to_objects(mock_income_file: str) -> None:
    """Тестируем чтение файла."""
    with patch(
        'builtins.open', mock_open(read_data=mock_income_file)
    ):
        engineers = csv_files_to_objects(['test.csv'])
        assert len(engineers) == 3


def test_csv_files_to_objects_empty_file(
    mock_income_file_empty: str
) -> None:
    """Тестируем чтение пустого файла."""
    with patch("builtins.open", mock_open(read_data=mock_income_file_empty)):
        engineers = csv_files_to_objects(["empty.csv"])
        assert len(engineers) == 0
