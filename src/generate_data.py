import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats 
#making results reproducible
np.random.seed(42)
#generate 10000 hypothetical biomarker measurements from normal distributions
concentrations = np.random.normal(loc=15, scale=3, size=10000)     #loc - mean , scale - standard deviation
#print(concentrations)
sample_mean = np.mean(concentrations)
sample_std = np.std(concentrations) 
distribution = stats.norm(loc=sample_mean, scale=sample_std)
values = np.linspace(sample_mean - 4*sample_std, sample_mean + 4*sample_std, 10000)   #for plotting the distribution easily
prob_density = distribution.pdf(values)
print(plt.hist(concentrations, bins=40, density=True,  color='blue', edgecolor='black', label='Histogram of IL-1B Concentrations'))
print(plt.plot(values, prob_density))
print(plt.show())
#conc cannot be negative
concentrations = np.maximum(concentrations, 0)
#creating sample IDs
sample_ids = [f"Sample_{i+1}" for i in range(10000)]
#creating dataset
data = pd.DataFrame({
    'Sample_ID': sample_ids,
    'IL-1B_Concentration': concentrations
})
#saving to CSV
data.to_csv('hypothetical_biomarker_data.csv', index=False)
print("dataset generated successfully.")
print(data.head())
print("dataset description:")
print(data.describe())
