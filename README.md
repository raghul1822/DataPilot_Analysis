# 🧭 DataPilot – Data Profiling & Exploratory Data Analysis

**DataPilot** is a Python-powered data profiling and exploratory data analysis (EDA) application built with Streamlit. It helps users understand, inspect, analyze, and visualize CSV datasets through an interactive dashboard.

The application provides dataset overviews, statistical summaries, data quality checks, missing value analysis, duplicate detection, and interactive visualizations — all in one workspace.

---

## 🚀 Features

### 📂 Dataset Import
- Upload CSV datasets.
- Load built-in sample datasets.
- Validate uploaded files.
- Handle common CSV loading errors.
- Configurable upload size and row limits.

### 📊 Dataset Overview
- Total number of rows and columns.
- Missing values overview.
- Duplicate row detection.
- Dataset memory usage.
- Quick dataset statistics.

### 🔍 Data Profiling
- Automatic column type identification.
- Column-wise data profiling.
- Numerical statistical summaries.
- Missing value detection.
- Duplicate and data quality warnings.

### 📈 Interactive Data Visualization
- Numerical distribution using histograms.
- Top categorical value analysis.
- Interactive scatter plots.
- Correlation heatmaps.
- Interactive charts powered by Plotly.

### 📥 Data Export
- Preview dataset records.
- Download CSV data.

### 🎨 Interactive Dashboard
- Clean and professional dashboard interface.
- Streamlit-powered interactive components.
- Organized data exploration workspace.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computing |
| Plotly | Interactive visualizations |
| UV | Python package and environment management |
| Pytest | Automated testing |
| Ruff | Code formatting and linting |
| Git & GitHub | Version control |

---

## 📁 Project Structure

```text
Datapilot/
│
├── src/
│   └── datapilot/
│       ├── __init__.py
│       ├── charts.py
│       ├── loader.py
│       ├── profiler.py
│       └── samples.py
│
├── tests/
│   ├── test_charts.py
│   ├── test_loader.py
│   ├── test_profiler.py
│   └── test_samples.py
│
├── app.py
├── pyproject.toml
├── uv.lock
├── README.md
└── .gitignore
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/datapilot.git
```

### 2. Navigate to the project directory

```bash
cd datapilot
```

### 3. Install UV

If UV is not installed:

```bash
pip install uv
```

### 4. Install project dependencies

```bash
uv sync
```

### 5. Run the application

```bash
uv run streamlit run app.py
```

### 6. Open in your browser

```text
http://localhost:8501
```

---

## 🧪 Run Tests

Execute the automated test suite:

```bash
uv run pytest -v
```

## 🧹 Code Quality

Run Ruff linting:

```bash
uv run ruff check .
```

Format the project:

```bash
uv run ruff format .
```

---

## 💡 How It Works

1. Import a CSV dataset or load the sample dataset.
2. Inspect the dataset overview.
3. Explore individual columns and their data types.
4. Analyze missing values and duplicate records.
5. Review numerical statistical summaries.
6. Generate interactive visualizations.
7. Preview and download CSV data.

---

## 🎯 Project Objective

The objective of DataPilot is to simplify the initial stages of data analysis by bringing dataset inspection, data profiling, data quality checks, statistical analysis, and visualization into a single interactive application.

It is designed as a practical Python data analysis project with a modular architecture, reusable components, and automated tests.

---

## 🔮 Future Enhancements

- Excel file support.
- Advanced data quality reports.
- Automated data cleaning recommendations.
- Outlier detection.
- Advanced feature analysis.
- Correlation and feature relationship analysis.
- Automated EDA report generation.
- Machine learning readiness assessment.
- AI-powered natural language data analysis.
- Database connectivity.

---

## ⚠️ Current Limitations

- CSV file support is currently implemented.
- Dataset processing is subject to configured file-size and row limits.
- Uploaded datasets are processed during the application session and are not persistently stored.

---

## 👨‍💻 Author

**Raghul A.**

B.E. Computer Science and Engineering  
Aspiring AI Engineer | Python Developer

- GitHub: https://github.com/raghul1822
- LinkedIn: https://linkedin.com/in/raghul-ai

---

## 📄 License

This project is licensed under the MIT License.

---

⭐ If you find this project useful, consider giving it a star!