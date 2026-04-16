'''
This program reads a CSV file called records.csv
and displays its contents.
'''

import os
import csv

script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, "records.csv")

# Open and read the file
with open(file_path, "r") as file:
    reader = csv.DictReader(file)
    print(f"{'Name':<20} {'Roll No':<10} {'Program':<15} {'Year':<6} {'Group':<6}")
    print("-" * 60)
    for row in reader:
        print(f"{row['student_name']:<20} {row['roll_no']:<10} {row['program']:<15} {row['year']:<6} {row['group']:<6}")