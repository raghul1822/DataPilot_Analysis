"""DataPilot - Professional Data Profiling and Exploration Platform."""

import io

import streamlit as st

from datapilot import charts
from datapilot.loader import DataLoadError, load_csv
from datapilot.profiler import (
    dataset_overview,
    find_warnings,
    numeric_summary,
    profile_columns,
)
from datapilot.samples import make_sales_sample


# ============================================================
# 1. APPLICATION CONFIGURATION
# ============================================================

APP_NAME = "DataPilot"
APP_VERSION = "0.1.0"

MAX_UPLOAD_MB = 50
MAX_UPLOAD_BYTES = MAX_UPLOAD_MB * 1024 * 1024

st.set_page_config(
    page_title="DataPilot | Data Intelligence",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# 2. PROFESSIONAL UI STYLING
# ============================================================


def load_custom_css():
    """Apply custom professional dashboard styling."""

    st.markdown(
        """
        <style>
        @import url(
            'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap'
        );

        :root {
            --primary: #2563EB;
            --primary-hover: #1D4ED8;
            --background: #F8FAFC;
            --surface: #FFFFFF;
            --sidebar: #111827;
            --text: #0F172A;
            --muted: #64748B;
            --border: #E2E8F0;
        }

        
/* Main application typography */

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    color: #111827;
}

/* Main background */

.stApp {
    background-color: #F8FAFC;
}

/* Main headings */

h1, h2, h3, h4, h5, h6 {
    color: #111827 !important;
    font-weight: 700 !important;
}

/* Normal text */

p, li, label {
    color: #374151;
}

/* Descriptions and captions */

.stCaption,
.hero-description {
    color: #4B5563 !important;
}

/* Hero section */

.eyebrow {
    color: #374151 !important;
}

.hero-title {
    color: #111827 !important;
}

.hero-description {
    color: #4B5563 !important;
}

/* Metric cards */

[data-testid="stMetricLabel"] {
    color: #374151 !important;
}

[data-testid="stMetricValue"] {
    color: #111827 !important;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background-color: #111827;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
    color: #D1D5DB;
}

/* Data tables */

[data-testid="stDataFrame"] {
    color: #111827;
}

/* Tabs */

button[data-baseweb="tab"] {
    color: #374151 !important;
    font-weight: 600;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: #111827 !important;
}

/* Section labels */

.section-label {
    color: #4B5563 !important;
}


        </style>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# 3. DATASET LOADING
# ============================================================


@st.cache_data(show_spinner="Loading your dataset...")
def read_csv_bytes(file_bytes: bytes):
    """Read CSV content and cache the resulting DataFrame."""

    return load_csv(io.BytesIO(file_bytes))


def load_dataset():
    """Display upload controls and return a DataFrame."""

    st.markdown(
        '<div class="section-label">DATASET IMPORT</div>',
        unsafe_allow_html=True,
    )

    st.subheader("Upload your dataset")

    st.caption("Import a CSV file to start profiling, validating and exploring your data.")

    uploaded_file = st.file_uploader(
        "Choose a CSV file",
        type=["csv"],
        accept_multiple_files=False,
        key="dataset_uploader",
        help=f"Maximum file size: {MAX_UPLOAD_MB} MB",
    )

    use_sample = st.checkbox(
        "Use built-in sales sample dataset",
        value=False,
        key="use_sample",
    )

    if uploaded_file is not None:
        if uploaded_file.size == 0:
            st.error("The uploaded file is empty.")
            return None, None

        if uploaded_file.size > MAX_UPLOAD_BYTES:
            st.error(f"File exceeds the {MAX_UPLOAD_MB} MB limit.")
            return None, None

        try:
            df = read_csv_bytes(uploaded_file.getvalue())

            st.success(f"Successfully loaded {uploaded_file.name}")

            return df, uploaded_file.name

        except DataLoadError as exc:
            st.error(f"CSV loading error: {exc}")
            return None, None

        except Exception:
            st.error("An unexpected error occurred while loading your dataset.")
            return None, None

    if use_sample:
        return make_sales_sample(), "sales_sample.csv"

    return None, None


# ============================================================
# 4. SIDEBAR
# ============================================================


def render_sidebar():
    """Render the application sidebar."""

    with st.sidebar:
        st.markdown(
            """
            <div style="padding: 14px 0 20px;">
                <div class="brand-title">🧭 DataPilot</div>
                <div class="brand-subtitle">
                    DATA INTELLIGENCE PLATFORM
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.divider()

        st.markdown("### Workspace")

        st.caption("Your personal workspace for dataset analysis.")

        st.markdown("### Platform")

        st.markdown(
            """
            - 📂 Dataset Import
            - 📊 Data Overview
            - 🔍 Data Profiling
            - 📈 Data Exploration
            - 🧹 Data Quality
            """
        )

        st.divider()

        st.markdown("### About DataPilot")

        st.caption(
            "A Python-powered data intelligence application "
            "for understanding and exploring datasets."
        )

        st.divider()

        st.caption(f"DataPilot v{APP_VERSION}")
        st.caption("Built with Python and Streamlit")


# ============================================================
# 5. APPLICATION HEADER
# ============================================================


def render_header():
    st.markdown(
        """
        <div class="eyebrow">DATA WORKSPACE</div>
        <div class="hero-title">Explore your data.</div>
        <div class="hero-description">
            Upload, profile, validate and visualize
            your datasets in one workspace.
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# 6. DATASET OVERVIEW
# ============================================================


def render_overview(df, filename):
    """Display dataset overview metrics."""

    overview = dataset_overview(df)

    st.markdown("## Dataset Overview")

    st.caption(f"Currently analyzing: {filename}")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        label="Total Rows",
        value=f"{overview['rows']:,}",
    )

    col2.metric(
        label="Total Columns",
        value=f"{overview['columns']:,}",
    )

    col3.metric(
        label="Missing Cells",
        value=f"{overview['missing_cells_pct']}%",
    )

    col4.metric(
        label="Duplicate Rows",
        value=f"{overview['duplicate_rows']:,}",
    )

    st.caption(f"Memory usage: {overview['memory_mb']} MB")


# ============================================================
# 7. DATA PREVIEW
# ============================================================


def render_preview(df, filename):
    """Display dataset preview and CSV download."""

    st.subheader("Dataset Preview")

    st.caption(f"{len(df):,} rows × {len(df.columns):,} columns")

    preview_rows = st.selectbox(
        "Rows to display",
        options=[10, 25, 50, 100, 200],
        index=3,
        key="preview_rows",
    )

    st.dataframe(
        df.head(preview_rows),
        width="stretch",
        hide_index=True,
    )

    st.divider()

    st.subheader("Export Dataset")

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇ Download CSV",
        data=csv_data,
        file_name=(f"processed_{filename.rsplit('.', 1)[0]}.csv"),
        mime="text/csv",
    )


# ============================================================
# 8. DATA PROFILING
# ============================================================


def render_profile(df):
    """Display column profiles and data quality warnings."""

    st.subheader("Data Quality Analysis")

    profile = profile_columns(df)
    warnings = find_warnings(df, profile)

    if warnings:
        st.markdown("### ⚠️ Data Quality Warnings")

        for warning in warnings:
            st.warning(warning)

    else:
        st.success("No data-quality issues detected by the current checks.")

    st.divider()

    st.markdown("### Column Information")

    st.dataframe(
        profile,
        width="stretch",
        hide_index=True,
    )

    st.divider()

    st.markdown("### Numerical Statistics")

    summary = numeric_summary(df)

    if not summary.empty:
        st.dataframe(
            summary,
            width="stretch",
        )

    else:
        st.info("No numerical columns were found in this dataset.")


# ============================================================
# 9. DATA EXPLORATION
# ============================================================


def render_explore(df):
    """Display interactive data visualizations."""

    st.subheader("Interactive Data Exploration")

    all_columns = df.columns.tolist()

    numeric_columns = df.select_dtypes(include="number").columns.tolist()

    categorical_columns = [
        column
        for column in all_columns
        if column not in numeric_columns and df[column].nunique() <= 20
    ]

    if not all_columns:
        st.warning("No columns available for exploration.")
        return

    # Single column analysis

    st.markdown("### 1. Single Column Analysis")

    selected_column = st.selectbox(
        "Select a column",
        options=all_columns,
        key="single_column",
    )

    if selected_column in numeric_columns:
        figure = charts.histogram(
            df,
            selected_column,
        )

    else:
        figure = charts.top_categories(
            df,
            selected_column,
        )

    st.plotly_chart(
        figure,
        width="stretch",
    )

    # Relationship analysis

    if len(numeric_columns) >= 2:
        st.divider()

        st.markdown("### 2. Relationship Analysis")

        col1, col2 = st.columns(2)

        x_axis = col1.selectbox(
            "X Axis",
            options=numeric_columns,
            index=0,
            key="x_axis",
        )

        y_axis = col2.selectbox(
            "Y Axis",
            options=numeric_columns,
            index=1,
            key="y_axis",
        )

        color_options = [None, *categorical_columns]

        color_by = st.selectbox(
            "Color By (Optional)",
            options=color_options,
            format_func=lambda value: "None" if value is None else value,
            key="color_by",
        )

        scatter_figure = charts.scatter(
            df,
            x_axis,
            y_axis,
            color=color_by,
        )

        st.plotly_chart(
            scatter_figure,
            width="stretch",
        )

        # Correlation analysis

        st.divider()

        st.markdown("### 3. Correlation Analysis")

        heatmap = charts.correlation_heatmap(df)

        st.plotly_chart(
            heatmap,
            width="stretch",
        )

    else:
        st.info(
            "At least two numerical columns are required for relationship and correlation analysis."
        )


# ============================================================
# 10. MAIN APPLICATION
# ============================================================


def main():
    """Run the DataPilot application."""

    load_custom_css()

    render_sidebar()

    render_header()

    st.divider()

    # Dataset import

    df, filename = load_dataset()

    if df is None:
        st.info(
            "Upload a CSV file above or enable the built-in sales sample dataset to get started."
        )

        st.markdown("### What you can do with DataPilot")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("#### 📊 Data Overview")
            st.caption("Understand dataset dimensions, missing values and duplicates.")

        with col2:
            st.markdown("#### 🔍 Data Profiling")
            st.caption("Inspect column types and numerical statistics.")

        with col3:
            st.markdown("#### 📈 Data Exploration")
            st.caption("Explore distributions and relationships with interactive charts.")

        return

    # Validate loaded dataset

    if df.empty or len(df.columns) == 0:
        st.error("The dataset contains no usable data.")
        return

    st.divider()

    # Dataset overview

    render_overview(df, filename)

    st.divider()

    # Data analysis workspace

    st.markdown("## Analysis Workspace")

    st.caption("Preview, profile and explore your uploaded dataset.")

    preview_tab, profile_tab, explore_tab = st.tabs(
        [
            "📋 Data Preview",
            "🔍 Data Profile",
            "📈 Data Exploration",
        ]
    )

    with preview_tab:
        render_preview(df, filename)

    with profile_tab:
        render_profile(df)

    with explore_tab:
        render_explore(df)


# ============================================================
# 11. APPLICATION ENTRY POINT
# ============================================================

if __name__ == "__main__":
    main()
