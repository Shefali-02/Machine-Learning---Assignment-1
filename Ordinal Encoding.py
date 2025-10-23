import pandas as pd
import numpy as np

# Example dataset
data = {'Color': ['Red', 'Blue', 'Green', 'Blue', 'Red', 'Green']}
df = pd.DataFrame(data)

# Manual ordinal encoding
unique_vals = list(df['Color'].unique())
ordinal_dict = {val: idx for idx, val in enumerate(unique_vals)}
df['Color_Encoded'] = df['Color'].map(ordinal_dict)

print(df)
