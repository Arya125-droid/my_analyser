import pytest
from exceptions import DataCleaningError
from modules.clean import auto_clean


def test_none_dataframe_raises_cleaning_error():
    with pytest.raises(
        DataCleaningError, match="Cannot clean an empty or uninitialized DataFrame"
    ):
        auto_clean(None)


def test_empty_dataframe_raises_cleaning_error(empty_df):
    with pytest.raises(
        DataCleaningError, match="Cannot clean an empty or uninitialized DataFrame"
    ):
        auto_clean(empty_df)


def test_invalid_fill_strategy_raises_cleaning_error(sample_df):
    with pytest.raises(DataCleaningError, match="Invalid fill_na_strategy"):
        auto_clean(sample_df, fill_na_strategy="invalid_strategy")
