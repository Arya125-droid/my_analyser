import pytest
import pandas as pd
import sys
from pathlib import Path

root_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root_dir))


@pytest.fixture
def sample_df():
    return pd.DataFrame(
        {
            "date": ["2026-01-01", "2026-01-02", "2026-01-03"],
            "revenue": [100, 150, 200],
            "profit": [20, 35, 50],
        }
    )


@pytest.fixture
def empty_df():
    return pd.DataFrame()


@pytest.fixture
def invalid_csv_path(tmp_path):
    file_path = tmp_path / "empty.csv"
    file_path.write_text("")
    return str(file_path)
