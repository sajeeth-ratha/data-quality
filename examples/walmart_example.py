# examples/walmart_example.py

import pandas as pd
from dq.engine import load_yaml, run_checks

DATA_PATH = "examples/data/walmart_sales.csv"
CONFIG_PATH = "config/walmart_rules.yaml"
DATASET_NAME = "walmart_raw"

df = pd.read_csv(DATA_PATH)

config = load_yaml(CONFIG_PATH)

try:
    report = run_checks(df, dataset_name=DATASET_NAME, config=config, verbose=True)
    print("\n DATA QUALITY PASS")
    if report["warnings"]:
        print(" Warnings:", report["warnings"])
except Exception as e:
    print("\n DATA QUALITY FAIL")
    print(str(e))
    raise
