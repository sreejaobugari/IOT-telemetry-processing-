import pandas as pd
import numpy as np
from datetime import datetime, timedelta

records = []

start = datetime(2025,11,1,9,0)

for i in range(1,41):

    records.append([
        f"DEV{i:03}",
        start + timedelta(minutes=i),
        f"B00{(i % 3)+1}",
        (i % 3)+1,
        np.random.randint(15,50),
        np.random.randint(20,30),
        np.random.randint(40,60)
    ])

df = pd.DataFrame(records,
                  columns=[
                    "device_id",
                    "timestamp",
                    "building_id",
                    "floor",
                    "energy_consumption",
                    "temperature",
                    "humidity"
                  ])

df.to_csv("../data/telemetry.csv",index=False)

print("Data generated")