import pandas as pd

from src.profiling.profiler import DataProfiler

data = pd.DataFrame(
    {
        "patient_id": ["P001", "P002", "P002"],
        "gender": ["F", "M", None],
    }
)

profile = DataProfiler().profile(data)

print(profile)