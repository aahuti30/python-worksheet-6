import pandas as pd

df1 = pd.DataFrame({
    'Name': ['Ira', 'Jane', 'Emily'],
    'Department': ['Sales', 'Marketing', 'HR']
})

df2 = pd.DataFrame({
    'Name': ['Ira', 'Jane', 'Emily'],
    'Experience (Years)': [5, 7, 3]
})

merged = pd.merge(df1, df2, on='Name')
print(merged)
