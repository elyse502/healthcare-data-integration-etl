import pandas as pd

from src.profiling.profiler import DataProfiler


def test_profile_returns_correct_dataset_dimensions():
    dataframe = pd.DataFrame(
        {
            "patient_id": ["P001", "P002", "P003"],
            "gender": ["M", "F", "M"],
        }
    )

    profile = DataProfiler().profile(dataframe)

    assert profile.rows == 3
    assert profile.columns == 2


def test_profile_returns_column_names_and_data_types():
    dataframe = pd.DataFrame(
        {
            "patient_id": ["P001", "P002"],
            "age": [25, 30],
        }
    )

    profile = DataProfiler().profile(dataframe)

    assert profile.column_names == ["patient_id", "age"]
    assert profile.data_types == {
        column: str(dtype) for column, dtype in dataframe.dtypes.items()
    }


def test_profile_counts_missing_values_per_column():
    dataframe = pd.DataFrame(
        {
            "patient_id": ["P001", None, "P003"],
            "gender": ["M", None, None],
        }
    )

    profile = DataProfiler().profile(dataframe)

    assert profile.missing_values == {
        "patient_id": 1,
        "gender": 2,
    }


def test_profile_counts_duplicate_rows():
    dataframe = pd.DataFrame(
        {
            "patient_id": ["P001", "P002", "P001"],
            "gender": ["M", "F", "M"],
        }
    )

    profile = DataProfiler().profile(dataframe)

    assert profile.duplicate_rows == 1


def test_profile_handles_empty_dataframe():
    dataframe = pd.DataFrame(columns=["patient_id", "gender"])

    profile = DataProfiler().profile(dataframe)

    assert profile.rows == 0
    assert profile.columns == 2
    assert profile.duplicate_rows == 0
    assert profile.missing_values == {
        "patient_id": 0,
        "gender": 0,
    }
