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