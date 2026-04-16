'''
This program creates a Staff class, takes input for
multiple staff members, saves to staff.csv, and
allows viewing all staff details.
'''

import csv
import os

class Staff:
    def __init__(self, emp_id, full_name, address, phone, marital_status, dependents, salary):
        self.emp_id         = emp_id
        self.full_name      = full_name
        self.address        = address
        self.phone          = phone
        self.marital_status = marital_status
        self.dependents     = dependents
        self.salary         = salary

script_dir = os.path.dirname(os.path.abspath(__file__))
filename = os.path.join(script_dir, "staff.csv")

fields   = ["emp_id", "full_name", "address", "phone_number",
            "marital_status", "dependents", "salary"]

def add_staff():
    try:
        emp_id   = input("Employee ID   : ")
        name     = input("Full Name     : ")
        address  = input("Address       : ")
        phone    = input("Phone Number  : ")
        marital  = input("Marital Status: ")
        deps     = input("Dependents    : ")
        salary   = input("Salary        : ")

        write_header = not os.path.exists(filename)

        with open(filename, "a", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            if write_header:
                writer.writeheader()
            writer.writerow({
                "emp_id": emp_id, "full_name": name, "address": address,
                "phone_number": phone, "marital_status": marital,
                "dependents": deps, "salary": salary
            })
        print("Staff added successfully!\n")

    except Exception as e:
        print(f"Error: {e}")

def view_staff():
    try:
        with open(filename, "r") as f:
            reader = csv.DictReader(f)
            print("\n--- Staff List ---")
            #to display in table for csv
            print(f"{'ID':<6} {'Name':<20} {'Address':<15} {'Phone':<15} {'Status':<10} {'Deps':<5} {'Salary':<10}")
            print("-" * 90)

            for row in reader:
                print(f"{row['emp_id']:<6} {row['full_name']:<20} {row['address']:<15} {row['phone_number']:<15} {row['marital_status']:<10} {row['dependents']:<5} {row['salary']:<10}")
    except FileNotFoundError:
        print("No staff records found.")

# Simple menu
while True:
    print("\n1. Add Staff  2. View Staff  3. Exit")
    choice = input("Choice: ")
    if choice == "1":
        add_staff()
    elif choice == "2":
        view_staff()
    else:
        break