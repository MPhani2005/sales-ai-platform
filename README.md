# 📊 Sales AI Platform

The **Sales AI Platform** is an enterprise-grade sales analytics and intelligence dashboard. It processes raw Olist e-commerce datasets using an ETL data pipeline, persists the integrated master dataset in a localized database emulation layer, and serves interactive visualizations alongside a GenAI-powered analytics chatbot.

---

## 🚀 Key Features

*   **Key Performance Indicators (KPIs)**: Interactive, beautifully designed metrics tracking total orders, revenue, average order value, and total unique customers.
*   **Monthly Revenue Trend**: Chronological, smooth interactive line chart detailing revenue performance month-over-month.
*   **Revenue by Customer State**: Regional gradient bar chart highlighting the top 10 revenue-generating states.
*   **AI Analytics Chatbot**: Real-time natural language chatbot powered by **Groq Llama-3.3-70B** to answer data questions (e.g. *“Which state generated the most revenue?”*). Includes a local rule-based analytical fallback system for offline execution.
*   **Automated Testing & Validation**: Automated pipeline filter test suites and pipeline accuracy scorecard evaluations.

---

## 🛠️ Technology Stack

*   **Frontend & UI**: [Streamlit](https://streamlit.io/) (Interactive Web Application Framework)
*   **Data Processing**: [Pandas](https://pandas.pydata.org/) & [NumPy](https://numpy.org/)
*   **Visualizations**: [Plotly Express](https://plotly.com/python/) (Interactive charting)
*   **Generative AI**: [Groq Python SDK](https://github.com/groq/groq-python) (running `llama-3.3-70b-versatile`)
*   **Configuration**: `python-dotenv` (Environment variables management)
*   **Testing**: `pytest` (Unit testing)

---

## 📂 Project Architecture

```directory
├── dashboard/
│   └── app.py              # Streamlit dashboard & premium UI styling
├── data/
│   ├── olist_customers_dataset.csv   # Raw customers data (city, state)
│   ├── olist_orders_dataset.csv      # Raw order headers
│   ├── olist_order_items_dataset.csv # Raw order item prices/freight
│   └── sales_data.csv                # Persisted integrated database file
├── genai/
│   ├── __init__.py
│   └── chatbot.py          # Groq integration & local analysis fallbacks
├── ingestion/
│   ├── __init__.py
│   └── ingest.py           # Loads raw CSV files
├── pipeline/
│   ├── __init__.py
│   └── etl.py              # Cleans and merges raw tables
├── storage/
│   ├── __init__.py
│   └── db.py               # Local CSV database read/write layer
├── scripts/
│   ├── generate_mock_data.py  # Generates 150 realistic orders mapping to customer IDs
│   ├── test_groq.py           # Diagnostic tool for credentials
│   └── evaluate_groq.py       # Validates chatbot answer accuracy
├── tests/
│   ├── test_pipeline.py    # Pytest unit tests for clean filters
│   └── test_accuracy.py    # Computes data completeness & quality report
├── run_etl.py              # Root-level trigger to execute the ETL pipeline
├── requirements.txt        # Python package dependencies
├── .env                    # Environment variables (API credentials)
└── README.md               # Project documentation
```

---

## 📈 Enhancements & Fixes Implemented

To bring this codebase to production-grade quality, the following improvements were made:
1.  **Data Alignment & Mock Data Generation**: Designed `scripts/generate_mock_data.py` to create 150 realistic orders. Corrected the customer mapping to use valid hex hashes from the customer dataset, resolving a bug that was creating empty/`NaN` locations.
2.  **Streamlit sys.path Handling**: Configured `dashboard/app.py` to automatically resolve the root folder path, preventing `ModuleNotFoundError: No module named 'storage'` when launching the app.
3.  **Groq API Resiliency**: Wrapped the Groq chatbot API request in a `try...except` block to prevent web app crashes if the API token is invalid or if the network is disconnected.
4.  **Zero-Division Protection**: Updated `tests/test_accuracy.py` to avoid a division by zero error if the database file is empty.
5.  **Removed Stale Cache**: Removed streamlit caching from the main database loader in `dashboard/app.py` to ensure dashboard updates occur instantly upon running the ETL pipeline.
6.  **Premium Dashboard Styling**: Injected a modern glassmorphic theme with a dark layout, custom Google Font (Outfit), hover animations, and customized Plotly Indigo-gradient chart styles.

---

## ⚙️ Running Locally

### 1. Installation
Activate your virtual environment and install the required dependencies:
```powershell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Prepare Data (Generate & Merge)
Generate 150 mock orders and run the ETL process to rebuild `sales_data.csv`:
```powershell
python scripts/generate_mock_data.py
python run_etl.py
```

### 3. Run Verification Tests
Ensure all scripts and data scores are 100% accurate:
```powershell
python -m pytest tests/test_pipeline.py
python tests/test_accuracy.py
```

### 4. Launch Dashboard
```powershell
streamlit run dashboard/app.py
```
Streamlit will launch a server and open the web dashboard in your default browser at `http://localhost:8501`.

---

## 🔑 Environment Variables
Create a `.env` file in the root directory:
```env
GROQ_API_KEY=your_groq_api_key_here
```
