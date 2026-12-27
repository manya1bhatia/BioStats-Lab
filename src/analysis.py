import pandas as pd
df = pd.read_csv('hypothetical_biomarker_data.csv')
values = df['IL-1B_Concentration']
mean = values.mean()
std = values.std()
meadian = values.median()
mode = values.mode()
print("Biomarker data analysis:")
print("-----------------------------------")
print(f"Mean: {mean}")
print(f"Standard Deviation: {std}")
print(f"Median: {meadian}")
print(f"Mode: {mode}")