import pandas as pd

df1 = pd.DataFrame({
    'name': ['Ira', 'Jane', 'Emily'],
    'department': ['Sales', 'Marketing', 'HR']
})

df2 = pd.DataFrame({
    'name': ['Ira', 'Jane', 'Emily'],
    'experience (years)': [5, 7, 3]
})

merged = pd.merge(df1, df2, on='name')

sorted_df = merged.sort_values('experience (years)', ascending=False)
print(sorted_df)
