import pandas as pd

df_emp = pd.read_csv("employees.csv")
df_emp.columns = df_emp.columns.str.strip().str.replace("\ufeff", "").str.lower()

filtered = df_emp[df_emp['salary'] > 55000]
print(filtered[['name', 'department']])
