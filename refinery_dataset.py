import pandas as pd
import numpy as np

# Load original dataset
df = pd.read_csv("data/ai4i2020.csv")

# Equipment IDs
equipment_ids = ["P-101", "P-102", "P-103",
                 "C-201", "C-202",
                 "T-301"]

equipment_types = {
    "P-101": "Pump",
    "P-102": "Pump",
    "P-103": "Pump",
    "C-201": "Compressor",
    "C-202": "Compressor",
    "T-301": "Turbine"
}

# Assign equipment
df["Equipment_ID"] = np.random.choice(equipment_ids, len(df))
df["Equipment_Type"] = df["Equipment_ID"].map(equipment_types)

# Generate Pressure
df["Pressure"] = np.where(
    df["Equipment_Type"] == "Pump",
    np.random.uniform(2, 15, len(df)),
    np.where(
        df["Equipment_Type"] == "Compressor",
        np.random.uniform(5, 30, len(df)),
        np.random.uniform(10, 50, len(df))
    )
)

# Generate Flow Rate
df["Flow_Rate"] = np.where(
    df["Equipment_Type"] == "Pump",
    np.random.uniform(50, 500, len(df)),
    np.where(
        df["Equipment_Type"] == "Compressor",
        np.random.uniform(100, 1000, len(df)),
        np.random.uniform(500, 5000, len(df))
    )
)

# Save new dataset
df.to_csv("data/refinery_dataset.csv", index=False)

print("IOC refinery dataset created successfully!")
print("Shape:", df.shape)