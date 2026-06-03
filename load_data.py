import pandas as pd
from sqlalchemy import create_engine
import os

engine = create_engine("sqlite:///bluestock_mf.db")

folder = "data/processed"

for file in os.listdir(folder):

    if file.endswith(".csv"):

        path = os.path.join(folder, file)

        df = pd.read_csv(path)

        table_name = file.replace(".csv", "")

        df.to_sql(
            table_name,
            engine,
            if_exists="replace",
            index=False
        )

        print(f"Loaded: {file}")

print("All files loaded successfully.")