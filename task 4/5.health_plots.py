'''
This program reads the file "health_data.csv" using pandas
and creates scatter plots using matplotlib.

The following relationships are plotted:
1. Weight vs Height
2. Age vs Weight
3. Height vs Age
4. Gender vs Height
5. Gender vs Weight
'''

import pandas as pd
import matplotlib.pyplot as plt
import os

#Read CSV file
base_path = os.path.dirname(__file__)
file_path = os.path.join(base_path, "health_data.csv")

df = pd.read_csv(file_path)

print("Data:\n")
print(df)

#Weight vs Height
plt.figure()
plt.scatter(df["height"], df["weight"])
plt.xlabel("Height")
plt.ylabel("Weight")
plt.title("Weight vs Height")
plt.show()

#Age vs Weight
plt.figure()
plt.scatter(df["weight"], df["age"])
plt.xlabel("Weight")
plt.ylabel("Age")
plt.title("Age vs Weight")
plt.show()

#Height vs Age
plt.figure()
plt.scatter(df["age"], df["height"])
plt.xlabel("Age")
plt.ylabel("Height")
plt.title("Height vs Age")
plt.show()

#Gender vs Height
plt.figure()
plt.scatter(df["gender"], df["height"])
plt.xlabel("Gender")
plt.ylabel("Height")
plt.title("Gender vs Height")
plt.show()

#Gender vs Weight
plt.figure()
plt.scatter(df["gender"], df["weight"])
plt.xlabel("Gender")
plt.ylabel("Weight")
plt.title("Gender vs Weight")
plt.show()