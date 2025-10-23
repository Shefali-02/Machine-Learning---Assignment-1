import pandas as pd
import numpy as np
data = {
    'Age': [25, np.nan, 30, np.nan, 45, 50],
    'Salary': [50000, 60000, np.nan, 55000, np.nan, 65000]
}
df = pd.DataFrame(data)

mean_age = df['Age'][~df['Age'].isna()].mean()
df['Age'] = [mean_age if np.isnan(x) else x for x in df['Age']]

median_salary = np.median(df['Salary'][~df['Salary'].isna()])
df['Salary'] = [median_salary if np.isnan(x) else x for x in df['Salary']]

print(df)

