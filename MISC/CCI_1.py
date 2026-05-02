import itertools
import pandas as pd

# Define your possible values
data_points = {
    "brand": ["Apple", "Samsung"],
    "model": ["iPhone 12 Pro Max", "Other"],
    "storage": ["512GB", "128GB"],
    "condition": ["New", "Used"]
}

# Generate all permutations
keys = data_points.keys()
values = data_points.values()
permutations = [dict(zip(keys, v)) for v in itertools.product(*values)]

# Logic to assign Pass/Fail
for entry in permutations:
    if (entry["brand"] == "Apple" and 
        entry["model"] == "iPhone 12 Pro Max" and 
        entry["storage"] == "512GB" and 
        entry["condition"] == "New"):
        entry["expected_result"] = "Pass"
    else:
        entry["expected_result"] = "Fail"

# Export to CSV for Postman
df = pd.DataFrame(permutations)
df.to_csv("Device_Test_Data.csv", index=False)
print("CSV Created with", len(df), "rows!")