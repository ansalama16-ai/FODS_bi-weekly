'''
This program creates a Learner class and takes
input for all attributes, then displays details.
'''

class Learner:
    def __init__(self, roll_no, full_name, address, enrollment_year, program, group):
        self.roll_no         = roll_no
        self.full_name       = full_name
        self.address         = address
        self.enrollment_year = enrollment_year
        self.program         = program
        self.group           = group

    def display(self):
        print("\n--- Learner Details ---")
        print(f"Roll No         : {self.roll_no}")
        print(f"Full Name       : {self.full_name}")
        print(f"Address         : {self.address}")
        print(f"Enrollment Year : {self.enrollment_year}")
        print(f"Program         : {self.program}")
        print(f"Group           : {self.group}")

# Take input
roll   = input("Enter roll number: ")
name   = input("Enter full name: ")
addr   = input("Enter address: ")
year   = input("Enter enrollment year: ")
prog   = input("Enter program: ")
group  = input("Enter group: ")

learner = Learner(roll, name, addr, year, prog, group)
learner.display()