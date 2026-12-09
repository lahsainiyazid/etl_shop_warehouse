
# ELT Shop Warehouse

A data engineering project that implements an ELT pipeline using Python and PostgreSQL to ingest, transform, and organize e-commerce data into an analytical warehouse.

The project follows a layered warehouse architecture, separating raw data ingestion, staging transformations, and analytical marts.

## Architecture

```text
              Source Data
             (CSV Files)
                  |
                  v
          Python Ingestion
                  |
                  v
          +---------------+
          |     RAW       |
          |               |
          | Raw Orders    |
          | Watermarks    |
          +---------------+
                  |
                  v
          +---------------+
          |    STAGING    |
          |               |
          | Clean Orders  |
          | Customers     |
          | Products      |
          +---------------+
                  |
                  v
          +---------------+
          |     MARTS     |
          |               |
          | Analytical    |
          | Tables        |
          +---------------+
                  |
                  v
          Analytics & Reporting
```

## Key Features

- **Incremental Loading:** Processes new and updated records instead of reloading the entire dataset.
- **Watermark Tracking:** Maintains pipeline progress using timestamps and identifiers to track previously processed records.
- **Raw Layer:** Stores ingested source data before transformation.
- **Staging Layer:** Cleans, standardizes, and validates data before analytical use.
- **Marts Layer:** Organizes transformed data into analytical tables for reporting and business insights.
- **PostgreSQL:** Used as the warehouse database.

## Data Pipeline

### 1. Extraction and Loading
- Reads e-commerce data from CSV files.
- Loads source records into PostgreSQL.
- Tracks ingestion progress through a watermark table.

### 2. Staging Transformations
- Standardizes date formats.
- Handles data inconsistencies.
- Applies data validation and cleaning.
- Structures raw data into usable relational tables.

### 3. Data Marts
- Builds analytical tables from staging data.
- Organizes data for business-level analysis.
- Provides a foundation for reporting and downstream analytics.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Data ingestion and pipeline logic |
| PostgreSQL | Data warehouse |
| SQL | Transformations and data modeling |
| psycopg | Python-PostgreSQL connectivity |
| Git | Version control |

## Project Structure

```text
elt_warehouse/
│
├── src/
│   └── ...
│
├── sql/
│   ├── raw/
│   ├── staging/
│   └── marts/
│
├── data/
│   └── orders.csv
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

*Adjust the structure above to match the actual repository.*

## Getting Started

### Prerequisites

- Python 3.10+
- PostgreSQL
- Git

### Installation

Clone the repository:

```bash
git clone <repository-url>
cd elt_warehouse
```

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your environment variables in a `.env` file:

```env
DATABASE_URL=your_postgresql_connection_string
```

Run the pipeline:

```bash
python main.py
```

*Update the execution command according to your actual entry point.*

## Learning Objectives

This project explores fundamental data engineering concepts:

- ELT architecture and warehouse design.
- Incremental data ingestion.
- Watermark-based processing.
- Relational data modeling.
- SQL-based data transformations.
- Separation of raw, staging, and analytical layers.

## Future Improvements

- Introduce dbt for modular SQL transformations and data testing.
- Containerize the pipeline using Docker.
- Add automated orchestration with Apache Airflow.
- Implement pipeline logging and monitoring.
- Introduce automated data quality checks.

