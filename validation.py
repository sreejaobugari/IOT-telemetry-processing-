import pandas as pd
import re

df = pd.read_csv("../data/telemetry.csv")

pattern = r"^DEV\d{3}$"

valid_mask = (
        df["device_id"].fillna("").str.match(pattern)
)

df["timestamp"] = pd.to_datetime(
    df["timestamp"],
    errors="coerce"
)

valid_mask &= df["timestamp"].notna()

valid = df[valid_mask]

invalid = df[~valid_mask]

valid.to_csv("../output/valid_telemetry.csv",index=False)
invalid.to_csv("../output/invalid_telemetry.csv",index=False)