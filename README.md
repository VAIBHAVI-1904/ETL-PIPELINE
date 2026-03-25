# Sales ETL Pipeline

A lightweight Python ETL pipeline that extracts sales data from a CSV file, applies cleaning and enrichment transformations, and incrementally loads new records into a PostgreSQL database.

---

## What it does

```
CSV (Raw Data)
      ↓
Extract  —  reads sales_raw.csv with pandas
      ↓
Transform  —  deduplication, null removal, date parsing, revenue calculation
      ↓
Watermark Check  —  queries MAX(order_date) from the database
      ↓
Incremental Load  —  inserts only rows newer than the watermark
      ↓
PostgreSQL (sales table)
```

Running the pipeline multiple times is safe — only genuinely new records are inserted.

---

## Project structure

```
etl_pipeline/
├── etl/
│   ├── __init__.py
│   ├── db.py          # engine setup via environment variables
│   ├── extract.py     # CSV → DataFrame
│   ├── transform.py   # cleaning + revenue column
│   └── load.py        # watermark logic + PostgreSQL insert
├── data/              # raw CSV files (git-ignored)
├── main.py            # pipeline entry point
├── seed_data.py       # generates a realistic sample dataset
├── requirements.txt
├── .env.example       # copy to .env and fill in your credentials
└── .gitignore
```

---

## Setup

**1. Clone the repo and install dependencies**

```bash
git clone https://github.com/your-username/etl-pipeline.git
cd etl-pipeline
pip install -r requirements.txt
```

**2. Configure your database connection**

```bash
cp .env.example .env
```

Open `.env` and fill in your PostgreSQL credentials:

```
DB_USER=postgres
DB_PASSWORD=your_password_here
DB_HOST=localhost
DB_PORT=5432
DB_NAME=ecommerce
```

**3. Generate sample data**

```bash
python seed_data.py              # creates data/sales_raw.csv with 300 rows
python seed_data.py --rows 500   # or choose your own count
```

---

## Running the pipeline

```bash
python main.py
```

On the first run, the pipeline creates the `sales` table and loads all records. On subsequent runs, it checks the watermark and inserts only new rows.

You can also point it at a different source file:

```bash
python main.py --source data/my_other_file.csv
```

Logs are written to both stdout and `pipeline.log`.

---

## Design decisions

- **Incremental loading via watermark** — `MAX(order_date)` is used as the high-water mark. This keeps loads fast and avoids duplicate inserts without needing a separate tracking table.
- **Environment variables for credentials** — all connection details live in `.env` (git-ignored). `.env.example` documents the required variables without exposing real values.
- **Structured logging** — `logging` is used throughout instead of `print`, giving timestamped output at configurable severity levels.
- **Engine passed as a dependency** — the SQLAlchemy engine is created once in `main.py` and passed into `load_incremental()`, keeping the ETL modules stateless and independently testable.

---

## Tech stack

| Tool | Purpose |
|------|---------|
| Python 3.10+ | Core language |
| pandas | Data extraction and transformation |
| SQLAlchemy 2.x | Database abstraction layer |
| psycopg2-binary | PostgreSQL driver |
| python-dotenv | Environment variable management |
| PostgreSQL | Target database |
