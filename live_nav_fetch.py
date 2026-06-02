import requests
import pandas as pd
from pathlib import Path

schemes = {
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841"
}

output_dir = Path("data/raw")
output_dir.mkdir(parents=True, exist_ok=True)

for name, code in schemes.items():
    url = f"https://api.mfapi.in/mf/{code}"
    r = requests.get(url)
    r.raise_for_status()

    data = r.json()
    df = pd.DataFrame(data["data"])

    file_path = output_dir / f"{name}_nav.csv"
    df.to_csv(file_path, index=False)

    print(f"Saved {name} -> {file_path}")