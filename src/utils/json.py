from datetime import date, datetime

import pandas as pd


def to_json_serializable(value):
    """Convert objects into JSON-safe values."""
    if pd.isna(value):
        return None

    if isinstance(value, (pd.Timestamp, datetime, date)):
        return value.isoformat()

    return value

def row_to_json(row):
    """Convert a Pandas row into JSON."""

    return {
        column: to_json_serializable(value)
        for column, value in row.items()
    }