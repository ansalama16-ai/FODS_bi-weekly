'''
This program reads the file "health_data.csv",
calculates BMI using the formula BMI = weight / height,
and adds two new columns: BMI and Health_Status.

The Health_Status is assigned based on BMI values.
The updated data is then saved into a new CSV file.
'''

import pandas as pd
import os

#read from csv file
base_path = os.path.dirname(__file__)
file_path = os.path.join(base_path, "health_data.csv")
df = pd.read_csv(file_path)

#Display original data
print("Original Data:\n")
print(df)

#Calculate BMI
df["BMI"] = df["weight"] / (df["height"]/100) ** 2
df["Health_Status"] = ""

#conditions
df.loc[df["BMI"] < 18.5, "Health_Status"] = "Underweight"

df.loc[(df["BMI"] >= 18.5) & (df["BMI"] <= 24.9), "Health_Status"] = "Healthy range"

df.loc[(df["BMI"] >= 25) & (df["BMI"] <= 29.9), "Health_Status"] = "Overweight risk"

df.loc[(df["BMI"] >= 30) & (df["BMI"] <= 34.9), "Health_Status"] = "High risk of diabetes/heart disease"

df.loc[df["BMI"] >= 35, "Health_Status"] = "Critical health condition"

#updated data
print("\nUpdated Data with BMI and Health Status:\n")
print(df)

#save the updated data to new csv file
df.to_csv(os.path.join(base_path, "health_data_updated.csv"), index=False)
print("\nUpdated file saved as 'health_data_updated.csv'")