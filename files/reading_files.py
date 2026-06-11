# (.txt, .json, .csv)
import json
import csv

file_path = "C:/Users/Dell/Desktop/employees.txt"

try:
    with open(file_path, "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print(f"'{file_path}' was not found")
except PermissionError:
    print(f"You do not have permission to read '{file_path}'")


# json
file_path = "C:/Users/Dell/Desktop/output.json"

try:
    with open(file_path, "r") as file:
        content = json.load(file)
        print(content)
except FileNotFoundError:
    print(f"'{file_path}' was not found")
except PermissionError:
    print(f"You do not have permission to read '{file_path}'")

file_path = "C:/Users/Dell/Desktop/output.csv"

try:
    with open(file_path, "r") as file:
        content = csv.reader(file)
        for line in content:
            print(line)
except FileNotFoundError:
    print(f"'{file_path}' was not found")
except PermissionError:
    print(f"You do not have permission to read '{file_path}'")