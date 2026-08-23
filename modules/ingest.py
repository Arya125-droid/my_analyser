import pandas as pd
from pathlib import Path
from exceptions import DataIngestionError


def load_data(source, **kwargs):
    path = Path(source)
    ext = path.suffix.lower()
    loaders = {
        ".csv": pd.read_csv,
        ".xlsx": pd.read_excel,
        ".xls": pd.read_excel,
        ".parquet": pd.read_parquet,
        ".json": pd.read_json,
    }
    if ext not in loaders:
        raise DataIngestionError(
            f"Unsupported file format '{ext}'. Supported: {list(loaders.keys())}"
        )
    if not path.exists():
        raise DataIngestionError(f"File not found at path: {source}")
    if path.stat().st_size == 0:
        raise DataIngestionError(f"The loaded file '{source}' contains no data.")
    try:
        df = loaders[ext](source, **kwargs)
        if df.empty:
            raise DataIngestionError(f"The loaded file '{source}' contains no data.")
        print(f"Loaded dataset with shape {df.shape}")
        return df
    except Exception as e:
        if isinstance(e, DataIngestionError):
            raise e
        raise DataIngestionError(f"Failed to read file '{source}': {str(e)}") from e
