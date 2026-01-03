import csv
import os
from datetime import datetime

DATASET_PATH = "data/processed/online_learning_buffer.csv"

HEADERS = [
    "timestamp",
    "text",
    "predicted_label",
    "risk_level",
    "risk_score",
    "llm_hint",
    "source"
]

def initialize_dataset():
    if not os.path.exists(DATASET_PATH):
        with open(DATASET_PATH, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(HEADERS)

def append_sample(sample: dict):
    initialize_dataset()

    with open(DATASET_PATH, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            sample["timestamp"],
            sample["text"],
            sample["predicted_label"],
            sample["risk_level"],
            sample["risk_score"],
            sample["llm_hint"],
            sample["source"]
        ])
