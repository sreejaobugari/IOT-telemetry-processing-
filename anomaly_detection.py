import pandas as pd

df = pd.read_csv("../output/processed_events.csv")

mean_energy = df["energy_consumption"].mean()
std_energy = df["energy_consumption"].std()

df["z_score"] = (
    df["energy_consumption"] - mean_energy
) / std_energy

anomalies = df[
    abs(df["z_score"]) > 2
]

anomalies.to_csv(
    "../output/anomalies.csv",
    index=False
)

print(f"Anomalies Found: {len(anomalies)}")