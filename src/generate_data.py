import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats 
#making results reproducible
np.random.seed(42)
#generate 100 hypothetical biomarker measurements from normal distributions for 3 biomarkers with age and collection_date
il1b_concentrations = np.random.normal(loc=15, scale=3, size=100)
ammp8_concentrations = np.random.normal(loc=20, scale=4, size=100)
mip1A_concentrations = np.random.normal(loc=25, scale=5, size=100)
age_values = np.random.randint(20, 80, size=100)
collection_dates = pd.date_range(start='2026-01-01', periods=100, freq='D')
#conc cannot be negative
il1b_concentrations = np.maximum(il1b_concentrations, 0)
ammp8_concentrations = np.maximum(ammp8_concentrations, 0)
mip1A_concentrations = np.maximum(mip1A_concentrations, 0)
#creating sample IDs
sample_ids = [f"Sample_{i+1}" for i in range(100)]
#creating dataset
data = pd.DataFrame({
    'Sample_ID': sample_ids,
    'IL-1B_Concentration': il1b_concentrations,
    'AMMP8_Concentration': ammp8_concentrations,
    'MIP1A_Concentration': mip1A_concentrations,
    'Age': age_values,
    'Collection_Date': collection_dates
})
#saving to CSV
data.to_csv('hypothetical_biomarker_data.csv', index=False)     #not write index to CSV
print("dataset generated successfully.")
print(data.head())
print("dataset description:")
print(data.describe())
