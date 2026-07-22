from pathlib import Path
import pandas as pd

data = {
    "ID": ["P001", "P003"],
    "Full Name": ["Alice Smith", "David Paul"],
    "Sex": ["Female", "Male"],
    "Birth Date": ["15/01/1999", "2000-12-01"],
    "Telephone": ["+250788123456", "250788999111"],
    "District Name": ["Gasabo", "Nyarugenge"],
}

df = pd.DataFrame(data)

# Find project root (3 levels above this file: utils -> src -> project root)
project_root = Path(__file__).resolve().parents[2]

output_path = project_root / "data" / "raw" / "hospital_b" / "patients.xlsx"

# Create folders if they don't exist
output_path.parent.mkdir(parents=True, exist_ok=True)

df.to_excel(output_path, index=False, engine="openpyxl")

print(f"Excel file created successfully: {output_path}")