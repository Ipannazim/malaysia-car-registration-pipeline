from datetime import date

from config import SQL_DIR
from ingest import download_year
from load import load_raw_year, run_sql_file
from checks import run_checks          # change 1: import the checks

YEARS = [2026]


def main():
    for year in YEARS:
        download_year(year, force=(year == date.today().year))
        load_raw_year(year)

    run_sql_file(SQL_DIR / "03_clean.sql")
    run_checks()                        # change 2: run the checks after cleaning
    run_sql_file(SQL_DIR / "04_analytics_summary.sql")
    print("Pipeline finished")


if __name__ == "__main__":
    main()