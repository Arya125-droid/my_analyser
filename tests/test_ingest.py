import pytest
from exceptions import DataIngestionError
from modules.ingest import load_data


def test_missing_file_raises_ingestion_error():
    with pytest.raises(DataIngestionError, match="File not found at path"):
        load_data("non_existent_file.csv")


def test_unsupported_file_extension_raises_ingestion_error():
    with pytest.raises(DataIngestionError, match="Unsupported file format"):
        load_data("document.pdf")


def test_empty_file_raises_ingestion_error(invalid_csv_path):
    with pytest.raises(DataIngestionError, match="contains no data"):
        load_data(invalid_csv_path)
