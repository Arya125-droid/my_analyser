import pytest
import pandas as pd
from engine import DataEngine


@pytest.fixture
def sample_csv_file(tmp_path):
    """Creates a temporary CSV file for testing DataEngine ingestion."""
    df = pd.DataFrame(
        {
            "date": ["2026-01-01", "2026-01-02", "2026-01-03", "2026-01-04"],
            "revenue": [100, 150, None, 200],
            "profit": [20, 35, 50, 80],
            "category": ["A", "B", "A", "B"],
        }
    )
    file_path = tmp_path / "sample_data.csv"
    df.to_csv(file_path, index=False)
    return str(file_path)


def test_data_engine_init_and_load(sample_csv_file):
    # Test initialization with source
    engine = DataEngine(source=sample_csv_file)
    assert engine.df is not None
    assert engine.df.shape == (4, 4)

    # Test initialization without source and manual load chaining
    empty_engine = DataEngine()
    assert empty_engine.df is None
    empty_engine.load(sample_csv_file)
    assert empty_engine.df is not None


def test_data_engine_auto_clean(sample_csv_file):
    engine = DataEngine(sample_csv_file)
    engine.auto_clean(drop_duplicates=True, fill_na_strategy="median")

    # Check that missing value in revenue was filled
    assert engine.df["revenue"].isna().sum() == 0


def test_data_engine_encode_categorical(sample_csv_file):
    engine = DataEngine(sample_csv_file)
    engine.encode_categorical(max_onehot_cardinality=5)

    # Check for category_B (uppercase matching input values) or encoded column
    assert "category_B" in engine.df.columns or "category_encoded" in engine.df.columns


def test_data_engine_overview_and_outliers(sample_csv_file):
    engine = DataEngine(sample_csv_file)

    # overview prints to stdout and returns None
    engine.overview()

    # Outlier detection method check
    outliers = engine.detect_outlier(method="iqr")
    assert outliers is not None


def test_data_engine_plots(sample_csv_file, monkeypatch):
    # Prevent matplotlib from opening visual plot windows during tests
    import matplotlib.pyplot as plt

    monkeypatch.setattr(plt, "show", lambda: None)

    engine = DataEngine(sample_csv_file)
    engine.auto_clean()

    # Test standard plotting
    engine.plot(kind="scatter", x="revenue", y="profit")

    # Test dual-axis plotting
    engine.plot_dual_axis(
        x="date", y1="revenue", y2="profit", y1_kind="line", y2_kind="bar"
    )
