import pandas as pd
import numpy as np

# Example dataset
data = {'City': ['Paris', 'Tokyo', 'London', 'Tokyo', 'London', 'Paris']}
df = pd.DataFrame(data)

# Identify unique categories
unique_cities = df['City'].unique()

# Manually create one-hot columns
for city in unique_cities:
    df[city] = np.where(df['City'] == city, 1, 0)

print(df)
