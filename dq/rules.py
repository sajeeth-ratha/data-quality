# dq/rules.py

from __future__ import annotations
import pandas as pd


def required_columns(df: pd.DataFrame, columns: list[str]) -> dict | None:
    missing = [c for c in columns if c not in df.columns]
    if missing:
        return {"missing": missing}
    return None


def no_nulls(df: pd.DataFrame, columns: list[str]) -> dict | None:
    null_counts = {}
    for c in columns:
        if c in df.columns:
            n = int(df[c].isna().sum())
            if n > 0:
                null_counts[c] = n
    if null_counts:
        return null_counts
    return None


def unique_key(df: pd.DataFrame, columns: list[str]) -> dict | None:
    # duplicates based on business key
    if not all(c in df.columns for c in columns):
        return {"error": f"Some key columns not found: {columns}"}
    dup_count = int(df.duplicated(subset=columns).sum())
    if dup_count > 0:
        return {"duplicate_rows": dup_count, "key": columns}
    return None


def ranges(df: pd.DataFrame, rules: dict) -> dict | None:
    """
    rules example:
    {
      "Fuel_Price": {"min": 0},
      "Unemployment": {"min": 0, "max": 100}
    }
    """
    errors = {}
    for col, bounds in (rules or {}).items():
        if col not in df.columns:
            errors[col] = {"error": "column_missing"}
            continue

        s = df[col]
        # Ignore non-numeric safely
        if not pd.api.types.is_numeric_dtype(s):
            errors[col] = {"error": "not_numeric"}
            continue

        if "min" in bounds and bounds["min"] is not None:
            bad = int((s < bounds["min"]).sum())
            if bad:
                errors.setdefault(col, {})["below_min"] = bad

        if "max" in bounds and bounds["max"] is not None:
            bad = int((s > bounds["max"]).sum())
            if bad:
                errors.setdefault(col, {})["above_max"] = bad

    return errors or None


def warn_if_negative(df: pd.DataFrame, columns: list[str]) -> dict | None:
    """Warnings only (do not fail the pipeline)."""
    warnings = {}
    for c in columns or []:
        if c in df.columns and pd.api.types.is_numeric_dtype(df[c]):
            bad = int((df[c] < 0).sum())
            if bad:
                warnings[c] = bad
    return warnings or None
