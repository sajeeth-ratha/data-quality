# dq/engine.py

from __future__ import annotations
import pandas as pd
import yaml

from dq.exceptions import DataQualityError
from dq import rules as rule_impl


SUPPORTED_CHECKS = {
    "required_columns": rule_impl.required_columns,
    "no_nulls": rule_impl.no_nulls,
    "unique_key": rule_impl.unique_key,
    "ranges": rule_impl.ranges,
    "warn_if_negative": rule_impl.warn_if_negative,  # warning only
}


def load_yaml(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def run_checks(df: pd.DataFrame, dataset_name: str, config: dict, verbose: bool = True) -> dict:
    """
    Returns a report:
    {
      "status": "PASS" or "FAIL",
      "errors": {...},
      "warnings": {...}
    }
    """
    dataset_cfg = (config or {}).get(dataset_name)
    if not dataset_cfg:
        raise ValueError(f"No config found for dataset '{dataset_name}'")

    errors = {}
    warnings = {}

    for check_name, check_params in dataset_cfg.items():
        if check_name not in SUPPORTED_CHECKS:
            raise ValueError(f"Unsupported check '{check_name}' in config")

        fn = SUPPORTED_CHECKS[check_name]
        result = fn(df, check_params)

        if result:
            if check_name.startswith("warn_"):
                warnings[check_name] = result
            else:
                errors[check_name] = result

        if verbose:
            print(f"[DQ] {dataset_name} | {check_name}: {'OK' if not result else 'ISSUES'}")

    if errors:
        raise DataQualityError(dataset_name=dataset_name, errors=errors)

    return {"status": "PASS", "errors": {}, "warnings": warnings}
