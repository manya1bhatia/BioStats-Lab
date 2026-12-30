
# ----------------------------------
# INTRODUCE DATA QUALITY ISSUES
# ----------------------------------

# 1. Introduce randomly missing biomarker values
import numpy as np
import pandas as pd
data = pd.read_csv("hypothetical_biomarker_data.csv")
df = pd.DataFrame(data)
missing_il1b = np.random.choice(
    df.index,
    size=5,
    replace=False
)

df.loc[missing_il1b, "IL-1B_Concentration"] = np.nan


missing_ammp8 = np.random.choice(
    df.index,
    size=5,
    replace=False
)

df.loc[missing_ammp8, "AMMP8_Concentration"] = np.nan
missing_mip1a = np.random.choice(
    df.index,
    size=5,
    replace=False
)
df.loc[missing_mip1a, "MIP1A_Concentration"] = np.nan   

# 2. Introduce duplicate records

duplicate_rows = df.sample(n=3)

df = pd.concat(
    [df, duplicate_rows],
    ignore_index=True
)


# 3. Introduce invalid ages

invalid_age_positions = np.random.choice(
    df.index,
    size=3,
    replace=False
)

df.loc[invalid_age_positions, "Age"] = 150


# 4. Introduce invalid biomarker measurements

invalid_biomarker_positions = np.random.choice(
    df.index,
    size=3,
    replace=False
)

df.loc[
    invalid_biomarker_positions,
    "IL-1B_Concentration"
] = -10


# ----------------------------------
# SAVE THE IMPERFECT RAW DATASET
# ----------------------------------

df.to_csv(
    "hypothetical_biomarker_raw_data.csv",
    index=False
)

print("\nRaw dataset with quality issues generated!")

print("\nDataset dimensions:")
print(df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:")
print(df.duplicated().sum())

print("\nFirst five rows:")
print(df.head())
