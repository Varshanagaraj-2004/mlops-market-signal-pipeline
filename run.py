import pandas as pd
import numpy as np
import yaml
import json
import argparse
import logging
import time
import os

parser = argparse.ArgumentParser()

parser.add_argument("--input", required=True)
parser.add_argument("--config", required=True)
parser.add_argument("--output", required=True)
parser.add_argument("--log-file", required=True)

args = parser.parse_args()

logging.basicConfig(
    filename=args.log_file,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

start_time = time.time()

try:
    logging.info("Job Started")

    # Check files
    if not os.path.exists(args.input):
        raise FileNotFoundError("Input file not found")

    if not os.path.exists(args.config):
        raise FileNotFoundError("Config file not found")

    # Load config
    with open(args.config, "r") as f:
        config = yaml.safe_load(f)

    required_fields = ["seed", "window", "version"]

    for field in required_fields:
        if field not in config:
            raise ValueError(f"Missing config field: {field}")

    np.random.seed(config["seed"])

    logging.info("Config loaded")

    # Load CSV
    df = pd.read_csv(args.input)

    # Fix dataset structure
    df = df.iloc[:, 0].str.split(",", expand=True)

    df.columns = [
        "timestamp",
        "open",
        "high",
        "low",
        "close",
        "volume_btc",
        "volume_usd"
    ]

    if df.empty:
        raise ValueError("CSV file is empty")

    logging.info(f"Rows loaded: {len(df)}")

    # Convert close to numeric
    df["close"] = pd.to_numeric(df["close"])

    # Rolling mean
    window = config["window"]

    df["rolling_mean"] = (
        df["close"]
        .rolling(window=window)
        .mean()
    )

    logging.info("Rolling mean calculated")

    # Signal
    df["signal"] = (
        df["close"] > df["rolling_mean"]
    ).astype(int)

    signal_rate = float(df["signal"].mean())

    latency_ms = int(
        (time.time() - start_time) * 1000
    )

    metrics = {
        "version": config["version"],
        "rows_processed": int(len(df)),
        "metric": "signal_rate",
        "value": round(signal_rate, 4),
        "latency_ms": latency_ms,
        "seed": config["seed"],
        "status": "success"
    }

    with open(args.output, "w") as f:
        json.dump(metrics, f, indent=4)

    logging.info("Metrics generated")
    logging.info("Job completed successfully")

    print(json.dumps(metrics, indent=4))

except Exception as e:

    error_metrics = {
        "version": "v1",
        "status": "error",
        "error_message": str(e)
    }

    with open(args.output, "w") as f:
        json.dump(error_metrics, f, indent=4)

    logging.error(str(e))

    print(json.dumps(error_metrics, indent=4))