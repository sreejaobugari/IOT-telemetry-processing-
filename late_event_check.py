import pandas as pd

df = pd.read_csv("../output/valid_telemetry.csv")

df["timestamp"] = pd.to_datetime(df["timestamp"])

max_time = df["timestamp"].max()

watermark = max_time - pd.Timedelta(hours=1)

late_events = df[df["timestamp"] < watermark].copy()

late_events = late_events[
    late_events["device_id"] == "DEV050"
]

normal_events = df[
    ~df.index.isin(late_events.index)
].copy()

late_events["late_event"] = True
normal_events["late_event"] = False

late_events.to_csv(
    "../output/late_events.csv",
    index=False
)

normal_events.to_csv(
    "../output/processed_events.csv",
    index=False
)

print(f"Late Events: {len(late_events)}")
print(f"Processed Events: {len(normal_events)}")