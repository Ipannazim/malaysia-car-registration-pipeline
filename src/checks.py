import pyarrow.parquet as pq
from sqlalchemy import text

from config import RAW_DIR, DATE_COL
from load import get_engine


def run_checks():
    failures = []
    engine = get_engine()

    with engine.connect() as conn:
        # 1. raw table is not empty
        total = conn.execute(text("SELECT COUNT(*) FROM raw.car_registrations")).scalar()
        if total == 0:
            failures.append("raw.car_registrations is empty")

        # 2. each loaded file has the same row count as the file itself
        rows = conn.execute(text(
            "SELECT source_file, COUNT(*) FROM raw.car_registrations GROUP BY source_file"
        )).fetchall()
        for source_file, n in rows:
            expected = pq.ParquetFile(RAW_DIR / source_file).metadata.num_rows
            if n != expected:
                failures.append(f"{source_file}: database has {n} rows, file has {expected}")

        # 3. clean table kept every row that has a date
        raw_with_date = conn.execute(text(
            f"SELECT COUNT(*) FROM raw.car_registrations WHERE {DATE_COL} IS NOT NULL"
        )).scalar()
        clean_rows = conn.execute(text("SELECT COUNT(*) FROM clean.car_registrations")).scalar()
        if raw_with_date != clean_rows:
            failures.append(f"clean has {clean_rows} rows but raw has {raw_with_date} with a date")

        # 4. no registrations dated in the future
        future = conn.execute(text(
            "SELECT COUNT(*) FROM clean.car_registrations "
            "WHERE registration_date > CAST(GETDATE() AS DATE)"
        )).scalar()
        if future > 0:
            failures.append(f"{future} rows have a future date")

        # 5. at most 16 states plus Rakan Niaga
        states = conn.execute(text(
            "SELECT COUNT(DISTINCT state) FROM clean.car_registrations"
        )).scalar()
        if states > 17:
            failures.append(f"{states} distinct states found, expected at most 17")

    if failures:
        raise SystemExit("DATA CHECKS FAILED:\n- " + "\n- ".join(failures))
    print("All data checks passed")


if __name__ == "__main__":
    run_checks()