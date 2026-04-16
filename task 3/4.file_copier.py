'''
This program copies content from one file to another.
Uses try/except to handle file errors.
'''

import os
script_dir = os.path.dirname(os.path.abspath(__file__))

src  = input("Enter source file name: ")
dest = input("Enter destination file name: ")

src_path  = os.path.join(script_dir, src)
dest_path = os.path.join(script_dir, dest)

try:
    if not os.path.exists(src_path):
        raise FileNotFoundError(f"Input file '{src}' does not exist.")
    
    if os.path.exists(dest_path):
        raise FileExistsError(f"Output file '{dest}' already exists.")
    
    with open(src_path, "r") as infile:
        content = infile.read()
    
    with open(dest_path, "w") as outfile:
        outfile.write(content)
    
    print("File copied successfully!")

except FileNotFoundError as e:
    print(f"Error: {e}")
except FileExistsError as e:
    print(f"Error: {e}")