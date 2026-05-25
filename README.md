# XAU/USD Real-Time Data Pipeline & Analytics Dashboard

A real-time gold market analytics pipeline built using Python, PostgreSQL, Streamlit, SQLAlchemy, and Plotly.

This project continuously fetches XAU/USD candle data, validates and processes the market metrics, stores them in PostgreSQL, and visualizes everything in a live analytics dashboard.

---

# Features

## Real-Time Data Ingestion

* Fetches live XAU/USD market candle data
* Configurable interval support
* Automatic duplicate handling
* Batch database insertion

---

## Data Validation

* Validates candle structure
* Prevents invalid market data insertion
* Ensures high/low/open/close consistency

---

## Metrics Processing

Calculates:

* Candle spread
* Candle body size
* Candle direction
* Volatility percentage
* Upper wick
* Lower wick
* Range size

---

## Analytics Dashboard

Built with Streamlit and Plotly.

Includes:

* Candlestick chart
* SMA trend visualization
* Volatility chart
* Wick analysis
* Spread histogram
* Candle direction analysis
* Live metrics table
* Auto-refresh dashboard

---

## Alert System

Supports:

* High volatility alerts
* Large wick detection
* Bullish/Bearish candle alerts

Alerts are shown:

* In dashboard UI
* In pipeline logs

---

## CSV Export

Exports processed metrics automatically for external analysis.

---

# Technologies Used

* Python
* PostgreSQL
* SQLAlchemy
* Streamlit
* Plotly
* Pandas

---

# Project Structure

```text
app/
├── alerts/
├── analytics/
├── config/
├── dashboard/
├── database/
├── export/
├── ingestion/
├── logging/
├── processing/
├── scheduler/
└── validation/
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/HimanshuMNirmal/XAUUSD-ETL.git
cd xauusd-data-pipeline
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

Activate:

### Linux / Mac

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

---

## Install Requirements

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file:

```env
API_KEY=your_api_key

DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=gold_pipeline
```

---

# Run Application

```bash
python main.py
```

This will automatically:

* connect database
* create tables
* start pipeline
* launch dashboard

---

# Dashboard

Default dashboard URL:

```text
http://localhost:8501
```

---

# Future Improvements

* Docker support
* Apache Airflow integration
* Telegram alerts
* Discord alerts
* RSI / MACD indicators
* Machine learning predictions
* Multi-symbol support
* Kafka streaming

---

# Author

Himanshu Nirmal

---

# License

MIT License
