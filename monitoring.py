import logging
import pandas as pd

logging.basicConfig(
    filename="../logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

valid = pd.read_csv("../output/valid_telemetry.csv")
invalid = pd.read_csv("../output/invalid_telemetry.csv")
late = pd.read_csv("../output/late_events.csv")
anomalies = pd.read_csv("../output/anomalies.csv")

logging.info("Pipeline Started")
logging.info(f"Valid Records = {len(valid)}")
logging.info(f"Invalid Records = {len(invalid)}")
logging.info(f"Late Events = {len(late)}")
logging.info(f"Anomalies Found = {len(anomalies)}")
logging.info("Pipeline Execution Completed Successfully")

print("Monitoring completed.")
