import re
import urllib.parse
from datetime import datetime

import pandas as pd
from sqlalchemy import create_engine, text

from config import RAW_DIR, SQL_SERVER, SQL_DATABASE, DATE_COL


def get_engine():
    """Connection to SQL Server using your Windows login."""
    odbc = (
        "DRIVER={ODBC Driver 18 for SQL Server};"
        f"SERVER={SQL_SERVER};DATABASE={SQL_DATABASE};"
        "Trusted_Connection=yes;TrustServerCertificate=yes;"
    )
    url = "mssql+pyodbc:///?odbc_connect=" + urllib.parse.quote_plus(odbc)
    return create_engine(url, fast_executemany=True)


def load_raw_year(year):
    """Load one yearly file into raw.car_registrations."""
    file_path = RAW_DIR / f"cars_{year}.parquet"
    df = pd.read_parquet(file_path)

    df.columns = [c.lower() for c in df.columns]
    df[DATE_COL] = pd.to_datetime(df[DATE_COL])
    df["source_file"] = file_path.name      # where each row came from
    df["loaded_at"] = datetime.now()        # when it was loaded

    engine = get_engine()
    with engine.begin() as conn:
        exists = conn.execute(text("SELECT OBJECT_ID('raw.car_registrations', 'U')")).scalar()
        if exists:
            # makes rerunning safe: remove this file's old rows first
            conn.execute(
                text("DELETE FROM raw.car_registrations WHERE source_file = :f"),
                {"f": file_path.name},
            )
        df.to_sql("car_registrations", conn, schema="raw",
                  if_exists="append", index=False, chunksize=10000)
    print(f"Loaded {len(df):,} rows from {file_path.name}")


def run_sql_file(path):
    """Run a .sql file. SQL Server's GO line is split out because Python can't send it."""
    script = path.read_text(encoding="utf-8")
    batches = re.split(r"^\s*GO\s*$", script, flags=re.IGNORECASE | re.MULTILINE)
    engine = get_engine()
    with engine.begin() as conn:
        for batch in batches:
            if batch.strip():
                conn.exec_driver_sql(batch)
    print(f"Ran {path.name}")