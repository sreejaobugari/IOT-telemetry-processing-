import pandas as pd

df = pd.read_csv("../output/valid_telemetry.csv")

df["timestamp"] = pd.to_datetime(df["timestamp"])

df["hour"] = df["timestamp"].dt.floor("h")

hourly = (
    df.groupby("hour")["energy_consumption"]
      .sum()
      .reset_index()
)

hourly = hourly.rename(
    columns={
        "energy_consumption":"total_energy"
    }
)

hourly.to_csv(
    "../output/hourly_energy_usage.csv",
    index=False
)

print("Hourly aggregation completed.")