## Data Quality Framework (Python)

A minimal, reusable data quality framework for validating datasets before loading them into a data warehouse.

### Features
- Config-driven rules (YAML)
- Reusable checks: required columns, null checks, unique keys, numeric ranges
- Warning-only checks (e.g., negative sales)

### Run
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt


python -m examples.walmart_example
