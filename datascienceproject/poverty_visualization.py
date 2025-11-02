import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Check current directory
print("Current working directory:", os.getcwd())

# Define your CSV file name
csv_file = "API_SI.POV.DDAY_DS2_en_csv_v2_128451.csv"
print("Looking for file:", csv_file)

# Load the data (skip first 4 rows - World Bank format)
data = pd.read_csv(csv_file, skiprows=4)

# Display first few rows
print("\nDataset preview:")
print(data.head())
print("\nAvailable columns:")
print(data.columns[-10:])  # show last 10 columns (usually the years)

# Basic cleaning - keep useful columns only
data = data[['Country Name', 'Country Code', 'Indicator Name', 'Indicator Code', '2024']]
data = data.rename(columns={'2024': 'Poverty_Rate'})


# Drop missing values
data = data.dropna()

# Plot poverty rates by region/country
plt.figure(figsize=(10,6))
sns.barplot(data=data.sort_values('Poverty_Rate').head(10),
            x='Poverty_Rate', y='Country Name', palette='viridis')
plt.title("Countries with Lowest Poverty Rates (2024)")
plt.xlabel("Poverty Rate (%)")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig("poverty_chart.png")
plt.show()

