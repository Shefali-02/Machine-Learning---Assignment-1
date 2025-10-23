import pandas as pd
import numpy as np

data = {'City': ['Paris', 'Tokyo', 'London', 'Tokyo', 'London', 'Paris']}
df = pd.DataFrame(data)

unique_cities = df['City'].unique()

for city in unique_cities:
    df[city] = np.where(df['City'] == city, 1, 0)

print(df)

