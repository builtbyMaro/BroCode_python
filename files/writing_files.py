# (.txt, .json, .csv)
import json
import csv

# .txt
employees = ["Eugene", "Squidward", "Spongebob", "Patrick"]

file_path = "C:\\Users\\Dell\\Desktop\\employees.txt"

try:
    with open(file_path, "w") as file:
        for employee in employees:
            file.write(employee + "\n" )
        print(f"txt file '{file_path}' was created")
except FileExistsError:
    print("File already exists")


# .json

employee = {
    "name": "Spongebob",
    "age": 30,
    "position": "cook"
}

file_path = "C:\\Users\\Dell\\Desktop\\output.json"

try:
    with open(file_path, "w") as file:
        json.dump(employee, file, indent=4)
        print(f"json file '{file_path}' was created")
except FileExistsError:
    print("File already exists")


# .csv

employees = [["Name", "Age", "Job"],
            ["Spongebob", 30, "Cook"],
            ["Patrick", 37, "Unemployed"],
            ["Sandy", 27, "Scientist"]]

file_path = "C:\\Users\\Dell\\Desktop\\output.csv"

try:
    with open(file_path, "w", newline="") as file:
        writer = csv.writer(file)
        for row in employees:
            writer.writerow(row)
        print(f"csv file '{file_path}' was created")
except FileExistsError:
    print("File already exists")