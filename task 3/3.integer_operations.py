'''
This program takes a list of integers, performs
arithmetic operations and saves results to a file.
'''

from datetime import datetime
import os

script_dir = os.path.dirname(os.path.abspath(__file__))
filename = os.path.join(script_dir, "results.txt")

while True:
    numbers_input = input("Enter integers separated by spaces (or 'exit' to quit): ")
    
    if numbers_input.lower() == "exit":
        break

    numbers = list(map(int, numbers_input.split()))
    
    total       = sum(numbers)
    subtraction = numbers[0] - sum(numbers[1:])
    product     = 1
    for n in numbers:
        product *= n
    division = numbers[0] / numbers[1] if numbers[1] != 0 else "undefined"

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(filename, "a") as f:
        f.write(f"\n[{timestamp}]\n")
        f.write(f"Numbers     : {numbers}\n")
        f.write(f"Addition    : {total}\n")
        f.write(f"Subtraction : {subtraction}\n")
        f.write(f"Multiplication: {product}\n")
        f.write(f"Division    : {division}\n")

# Display file contents on exit
print("\n--- File Contents ---")
with open(filename, "r") as f:
    print(f.read())