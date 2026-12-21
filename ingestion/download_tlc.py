from pathlib import Path
import requests
BASE_URL = "https://d37ci6vzurychx.cloudfront.net/trip-data"
RAW_DIR = Path("data/raw/tlc")

def download_month(year: int, month: int) -> Path:
    filename = f"yellow_tripdata_{year}-{month:02d}.parquet"
    destination = RAW_DIR / filename

    if destination.exists():
        print(f"Já existe: {destination}")
        return destination

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    response = requests.get(f"{BASE_URL}/{filename}", timeout=60)
    response.raise_for_status()
    destination.write_bytes(response.content)
    return destination

if __name__ == "__main__":
    download_month(2024, 1)