import pandas as pd

df_emp = pd.read_csv("employees.csv")
df_emp.columns = df_emp.columns.str.strip().str.lower()

df_emp['salary'] = pd.to_numeric(df_emp['salary'], errors='coerce')

print(df_emp.groupby('department')['salary'].agg(['min', 'max']))
