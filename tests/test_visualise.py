import pytest
from exceptions import ColumnNotFoundError, VisualizationError
from modules.visualise import plot_dual_axis


def test_missing_column_raises_column_not_found_error(sample_df):
    with pytest.raises(ColumnNotFoundError) as exc_info:
        plot_dual_axis(sample_df, x="date", y1="revenue", y2="non_existent_column")

    # Test custom exception attributes directly
    assert exc_info.value.column_name == "non_existent_column"
    assert "revenue" in exc_info.value.available_columns
    assert "Column 'non_existent_column' not found" in str(exc_info.value)


def test_invalid_plot_kind_raises_visualization_error(sample_df):
    with pytest.raises(VisualizationError, match="Unsupported plot type"):
        plot_dual_axis(sample_df, x="date", y1="revenue", y2="profit", y1_kind="pie")


def test_empty_df_raises_visualization_error(empty_df):
    with pytest.raises(
        VisualizationError, match="Cannot render plots on an empty DataFrame"
    ):
        plot_dual_axis(empty_df, x="date", y1="revenue", y2="profit")
