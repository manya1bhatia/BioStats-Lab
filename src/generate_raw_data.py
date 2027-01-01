
# ----------------------------------
# INTRODUCE DATA QUALITY ISSUES
# ----------------------------------

# 1. Introduce randomly missing biomarker values
import numpy as np
import pandas as pd
data = pd.read_csv("hypothetical_biomarker_data.csv")
df = pd.DataFrame(data)
np.random.seed(42)  # Set a random seed for reproducibility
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

duplicate_rows = df.sample(n=3,random_state=42)   #axis =0 means rows(default), axis=1 means columns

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

invalid_biomarker_positions = np.random.choice(               #returns random sample from a given 1-D array
    df.index,
    size=3,
    replace=False
)

df.loc[invalid_biomarker_positions,"IL-1B_Concentration"] = -10

# 5. Introduce a conflicting biomarker measurement
#find record with non missing IL1B measurement
valid_records = df.loc[df["IL-1B_Concentration"].notna()]
# Select the original Sample_001 record
conflicting_record = valid_records.loc[
    valid_records["Sample_ID"] == "Sample_1"
].iloc[[0]].copy()      #to prevent SettingWithCopyWarning, we use .copy() to create a copy of the selected record

# Change its IL1B measurement
conflicting_record.loc[:, "IL-1B_Concentration"] += 7

# Append the conflicting record
df = pd.concat([df, conflicting_record], ignore_index=True)

# ----------------------------------
# SAVE THE IMPERFECT RAW DATASET
# ----------------------------------
df.to_csv("hypothetical_biomarker_raw_data.csv",index=False)

