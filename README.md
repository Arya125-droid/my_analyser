# my_analyser
``my_analyser`` is a modular Python package designed to streamline end-to-end data processing workflows, from raw data ingestion and automated cleaning to exploratory statistical analysis and dual axis data visualization.

## Project Strcuture
```
my_analyser/
├── engine.py   
├── exceptions.py     
├── modules/               
│   ├── clean.py           # Missing value imputation & categorical encoding
│   ├── ingest.py          # Data ingestion and file loading
│   ├── stats.py           # Summary statistics & outlier detection
│   └── visualise.py       # Matplotlib/Seaborn charting engine
└── tests/                 # Unit testing suite
    ├── test_clean.py
    ├── test_engine.py
    ├── test_ingest.py
    └── test_visualise.py
```

---

## What was built & accomplished
* **Modular Core Architecture:** Decoupled data handling into dedicated modules (``clean``, ``ingest``, ``stats``, ``visualise``).
* **Automated Data Cleaning:** Built robust functions to handle missing values (mean, median, mode strategies) and perform one-hot categorical encoding while managing edge cases and string dtypes safely.
* **Comprehensive Visualization Toolkit:** Developed custom plotting functions supporting multiple chart types (``hist``, ``scatter``, ``bar``, ``correlation``) and dual-axis time-series visualization with pre-validation logic for chart types.
* **Full Unit Test Coverage:** Engineered isolated unit tests for all individual modules and the unified ``DataEngine`` pipeline using ``pytest`` fixtures, ``tmp_path`` and ``monkeypatch``.

---

## Quick Start & Usage

### 1. Unified Pipeline (``DataEngine``)
```Python
from engine import DataEngine

# Load dataset
engine = DataEngine("sales_data.csv")

# Clean dataset and encode categorical variables
engine.auto_clean(drop_duplicates=True, fill_na_strategy="median")
engine.encode_categorical(max_onehot_cardinality=5)

# Generate summary statistics and detect outliers
engine.overview()
outliers = engine.detect_outlier(method="iqr")

# Generate plots
engine.plot(kind="scatter", x="revenue", y="profit")
engine.plot_dual_axis(
    x="date", 
    y1="revenue", 
    y2="profit", 
    y1_kind="line", 
    y2_kind="bar"
)
```

---

## Running Unit Tests & Coverage Reports

Run the test suite across all modules and the engine using ``pytest`` and ``pytest-cov``:
```Python
python3 -m pytest --cov=modules --cov=engine --cov-report=term-missing
```