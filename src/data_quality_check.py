import pandas as pd

df = pd.read_csv("hypothetical_biomarker_raw_data.csv")
print('\nDataset dimensions:', df.shape)
print('\nDataset columns:', df.columns)
print('\nDataset info:')
df.info()
#missing values check
print("\nMissing values:")
print(df.isnull().sum())
#duplicate records check
print("\nDuplicate records:")
print(df.duplicated().sum())
#invalid ages check
print("\nInvalid ages:")
print(((df["Age"] < 0) | (df["Age"] > 80)).sum())
#invalid biomarker measurements check
print("\nInvalid biomarker measurements:")
print((df["IL-1B_Concentration"] < 0).sum())
print((df["AMMP8_Concentration"] < 0).sum())
print((df["MIP1A_Concentration"] < 0).sum())
#check datatypes 
print("\nData types:")
print(df.dtypes)
print("\nDuplicate Sample_IDs:")
print(df['Sample_ID'].duplicated().sum())
print("\nDuplicate Sample_IDs Records:")
print(df[df['Sample_ID'].duplicated(keep=False)])
print("\nUnique Biomarker Measurements per Sample_ID:")
measurements_counts=df.groupby('Sample_ID')[['IL-1B_Concentration', 'AMMP8_Concentration', 'MIP1A_Concentration']].nunique()
print(measurements_counts)
print("\nSamples with more than one unique measurement for any biomarker:")
conflicting_ids = measurements_counts[
    measurements_counts.gt(1).any(axis=1)
]

print(conflicting_ids)
# ----------------------------------
# DATA QUALITY FLAGGING
# ----------------------------------
def find_conflicting_samples(dataframe):

    # Select biomarker columns
    biomarker_columns = [
        "IL-1B_Concentration",
        "AMMP8_Concentration",
        "MIP1A_Concentration"
    ]
    # Count unique measurements per Sample_ID
    measurement_counts = dataframe.groupby(
        "Sample_ID"
    )[biomarker_columns].nunique()
    # Identify samples with conflicting measurements
    conflicting_ids = measurement_counts[
        measurement_counts.gt(1).any(axis=1)
    ]
    # Retrieve all records belonging to conflicting samples
    flagged_records = dataframe[
        dataframe["Sample_ID"].isin(conflicting_ids.index)
    ].copy()
    # Add an issue description
    flagged_records["Issue"] = "Conflicting biomarker measurements"

    return flagged_records
# Run the flagging function
flagged_records = find_conflicting_samples(df)

print("\nFlagged records:")
print(flagged_records)

# Save flagged records separately
flagged_records.to_csv("flagged_records.csv", index=False)

print("\nFlagged records saved successfully!")
