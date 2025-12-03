import pandas as pd

data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'Los Angeles', 'Chicago']
}

df = pd.DataFrame(data)
df['Salary'] = [50000, 60000, 70000]
print("Average Age =", df['Age'].mean())
print("Total Salary =", df['Salary'].sum())
