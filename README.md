# MLOps Market Signal Pipeline

## Overview

This project implements a simple MLOps-style batch processing pipeline for market data.

The pipeline:

* Loads market data from a CSV file
* Reads configuration from a YAML file
* Computes a rolling mean on the close price
* Generates trading signals
* Calculates performance metrics
* Produces logs and JSON outputs
* Supports both local execution and Docker execution

## Project Structure

```text
.
├── data.csv
├── config.yaml
├── requirements.txt
├── run.py
├── Dockerfile
├── metrics.json
├── run.log
└── README.md
```

## Configuration

The configuration file (`config.yaml`) contains:

```yaml
seed: 42
window: 5
version: "v1"
```

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## Local Execution

Run the pipeline:

```bash
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log
```

## Output Files

### metrics.json

Contains:

* version
* rows_processed
* signal_rate
* latency_ms
* seed
* status

Example:

```json
{
  "version": "v1",
  "rows_processed": 10000,
  "metric": "signal_rate",
  "value": 0.4989,
  "latency_ms": 38,
  "seed": 42,
  "status": "success"
}
```

### run.log

Contains execution logs including:

* Job start
* Configuration loading
* Data loading
* Rolling mean calculation
* Signal generation
* Metrics generation
* Job completion
* Error handling

## Docker

Build the Docker image:

```bash
docker build -t mlops-task .
```

Run the container:

```bash
docker run --rm mlops-task
```

## Validation

The application validates:

* Missing input files
* Missing configuration files
* Empty datasets
* Missing configuration fields
* Invalid processing inputs

## Reproducibility

The pipeline uses a configurable random seed to ensure reproducible execution.

## Author

Varsha Nagaraj
