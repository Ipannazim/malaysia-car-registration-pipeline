from datetime import date
import requests
from config import BASE_URL, RAW_DIR


def download_year(year, force=False):
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    path = RAW_DIR / f"cars_{year}.parquet"

    if path.exists() and not force:
        print(f"{path.name} already downloaded, skipping")
        return path

    url = BASE_URL.format(year=year)
    print(f"Downloading {url}")
    response = requests.get(url, timeout=120)
    response.raise_for_status()      # stops with an error if the download failed
    path.write_bytes(response.content)
    print(f"Saved {path}")
    return path


if __name__ == "__main__":           # runs only when you type: python src/ingest.py
    download_year(2026)