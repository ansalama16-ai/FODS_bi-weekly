'''
This program takes user input and appends
a new student record to records.csv.
'''

import os
import csv

script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, "records.csv")

# Take input from user
name   = input("Enter student name: ")
roll   = input("Enter roll number: ")
prog   = input("Enter program: ")
year   = input("Enter year: ")
group  = input("Enter group: ")

# Append to file
with open(file_path, "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([name, roll, prog, year, group])

print("Record added successfully!")