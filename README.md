#ETL BATCH PIPELINE

#OVERVIEW
This project is a Python-based ETL (Extract, Transform, Load) pipeline that reads order data from CSV, cleans and transforms it, and loads it into a PostgreSQL database. The pipeline uses in-memory buffers (`StringIO`) for efficient bulk loading.

WORKFLOW:
1. Extract: Read CSV data into a pandas DataFrame.
2. Load Raw Data: Push raw data to the staging table in PostgreSQL.
3. Transform: Clean data, handle missing values, type conversions, calculate `total_amount`.
4. Load Clean Data: Push transformed data into the fact table.

PROJECT STRUCTURE:
etl_batch_pipeline/
│
├─ src/
│ ├─ init.py
│ ├─ extract.py
│ ├─ transformation.py
│ ├─ load.py
│ ├─ connect.py
│ ├─ config.py
│ └─ main.py
│
├─ data/
│ └─ orders.csv
├─ execute_pipeline.py
├─ .env
├─ requirements.txt
└─ README.md

SETUP INSTRUCTIONS

1. Clone the repository
2. Install the dependencies:
    pip install -r requirements.txt
3. Create a .env file in the project root with PostgreSQL details:
    DB_HOST=localhost
    DB_NAME=etl_database
    DB_USER=postgres
    DB_PASSWORD=admin123
    DB_PORT=5432
4. Run the ETL pipeline
    python execute_pipeline.py