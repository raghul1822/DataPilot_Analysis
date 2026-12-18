# DataPilot – Data Profiling & Exploratory Data Analysis

**DataPilot** is a Python data profiling and exploratory data analysis (EDA) application built with Streamlit. Upload a CSV file and get a dataset overview, column-level profiling, data quality warnings, statistical summaries, interactive charts, and a downloadable export, all in one workspace.

---

## Features

### Dataset Import
- Upload a CSV file (up to 50 MB and 500,000 rows).
- Load the built-in synthetic sales sample (500 rows) to try the app without a file.
- Clear error messages for empty files, unparseable CSVs, files with no columns, and files that exceed the size or row limits.
- Blank and auto-named headers (such as `Unnamed: 2`) are renamed to readable names like `column_2`.

### Dataset Overview
- Total rows and columns.
- Percentage of missing cells.
- Number of duplicate rows.
- Dataset memory usage.

### Data Profiling
- Column type classification: numeric, boolean, datetime, categorical, text, or empty.
- Per-column details: pandas dtype, missing count and percentage, distinct values, and an example value.
- Numerical statistics: count, mean, standard deviation, min, quartiles, and max.
- Data quality warnings for duplicate rows, columns that are at least 50% empty, and columns with only one distinct value.

### Data Exploration
- Histograms for numeric columns.
- Top-15 value bar charts for all other columns.
- Scatter plots for any two numeric columns, with optional colour grouping by a categorical column.
- Correlation heatmap for all numeric columns.
- All charts are interactive, powered by Plotly.

### Data Preview & Export
- Preview 10, 25, 50, 100, or 200 rows.
- Download the loaded dataset as a CSV file.

---

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.10+ | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Data manipulation and profiling |
| NumPy | Numerical computing and sample data generation |
| Plotly | Interactive visualizations |
| uv | Python package and environment management |
| Pytest | Automated testing |
| Ruff | Linting and code formatting |
| GitHub Actions | Continuous integration |
| Git & GitHub | Version control |

---

## Project Structure

```text
Datapilot/
│
├── .github/
│   └── workflows/
│       └── ci.yml              # Lint, format check, and tests on every push and PR
│
├── src/
│   └── datapilot/
│       ├── __init__.py
│       ├── charts.py           # Plotly chart builders
│       ├── loader.py           # CSV loading and validation
│       ├── profiler.py         # Column and dataset profiling
│       └── samples.py          # Synthetic sales sample dataset
│
├── tests/
│   ├── test_charts.py
│   ├── test_loader.py
│   ├── test_profiler.py
│   └── test_samples.py
│
├── app.py                      # Streamlit user interface
├── pyproject.toml              # Project metadata, dependencies, and tool settings
├── uv.lock                     # Locked dependency versions
├── requirements.txt            # Pip-based install (alternative to uv)
├── LICENSE
├── .gitattributes
├── .python-version
├── README.md
└── .gitignore
```

The UI lives in `app.py`. All data logic lives in `src/datapilot/` and has no Streamlit dependency, which keeps it easy to test.

---

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/datapilot.git
```

### 2. Navigate to the project directory

```bash
cd datapilot
```

### 3. Install uv

If uv is not installed:

```bash
pip install uv
```

### 4. Install project dependencies

```bash
uv sync
```

This creates a local virtual environment and installs the app, plus the dev tools (pytest and ruff).

### 5. Run the application

```bash
uv run streamlit run app.py
```

### 6. Open in your browser

```text
http://localhost:8501
```

**Windows users:** the commands work in PowerShell or in WSL. If you run the app inside WSL2, open the same `localhost:8501` address in your Windows browser.

### Alternative: pip

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## Usage

1. Upload a CSV file, or tick **Use built-in sales sample dataset**. If both are provided, the uploaded file is used.
2. Review the **Dataset Overview** metrics.
3. Open the **Data Preview** tab to browse rows and download the data as CSV.
4. Open the **Data Profile** tab to see column types, missing values, data quality warnings, and numerical statistics.
5. Open the **Data Exploration** tab to chart a single column, compare two numeric columns, and view the correlation heatmap.

---

## Configuration

Limits are set as constants in code:

| Setting | Location | Default |
|---|---|---|
| Maximum upload size | `MAX_UPLOAD_MB` in `app.py` | 50 MB |
| Maximum rows | `MAX_ROWS` in `src/datapilot/loader.py` | 500,000 |

---

## Development

### Run the tests

```bash
uv run pytest -v
```

### Lint and format

```bash
uv run ruff check .
uv run ruff format .
```

To check formatting without changing files, as CI does:

```bash
uv run ruff format --check .
```

### Continuous integration

GitHub Actions runs `ruff check`, `ruff format --check`, and `pytest` on every push and pull request to `main` or `master`. The workflow is in `.github/workflows/ci.yml`.

---

## Project Objective

The objective of DataPilot is to simplify the early stages of data analysis by bringing dataset inspection, data profiling, data quality checks, statistical analysis, and visualization into a single interactive application.

It is designed as a practical Python data analysis project with a modular architecture, reusable components, and automated tests.

---

## Future Enhancements

- Excel file support.
- Automatic date detection and parsing, for time-based charts.
- Advanced data quality reports.
- Automated data cleaning recommendations.
- Outlier detection.
- Advanced feature analysis.
- Automated EDA report generation.
- Machine learning readiness assessment.
- Sales KPI dashboard with region and date filters.
- AI-powered natural language data analysis.
- Database connectivity.

---

## Current Limitations

- Only CSV files are supported.
- Files are limited to 50 MB and 500,000 rows.
- Date columns are not parsed automatically. Dates are classified as categorical or text, so time-based charts are not available yet.
- Uploaded datasets are processed during the current session and are not stored.

---

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

If you find this project useful, consider giving it a star!