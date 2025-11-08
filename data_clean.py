import pandas as pd
import numpy as np

df = pd.read_excel(r"G:\My Drive\Machine Learning Journy\Python Libaries\Numpy\Coding With Sagor Numpy lecture\Numpy with Pandas Practice\employee salary 1.xlsx")



df.drop(columns=["Net Salary"], inplace=True)
print(df.head())

print(df.isnull().sum())



#Fill missing value
df["Basic Salary"].fillna(df["Basic Salary"].mean(), inplace=True)
df["Days"].fillna(df["Days"].mean(), inplace=True)



#remove duplicate records
df.drop_duplicates(inplace=True)



#replace negative salary
df["Basic Salary"] = np.where(df["Basic Salary"] < 0, df["Basic Salary"].mean(), df["Basic Salary"])



#Days and Basic Salary dtypes convert float64 to int64
df["Days"] = df["Days"].astype("int64")
df["Basic Salary"] = df["Basic Salary"].astype("int64")


df.to_csv("Cleand_empoloye_Salary.csv", index=False)

print("Data Cleaning Complete")