import pandas as pd

data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'Los Angeles', 'Chicago']
}

df = pd.DataFrame(data)
df['Salary'] = [50000, 60000, 70000]
df2 = df.set_index('Name')
print(df2)

df3 = df2.reset_index()
print(df3)
