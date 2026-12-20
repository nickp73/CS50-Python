import csv

name = input("Enter your name: ")
age = input("Enter your age: ")

with open("user_data.csv", "a") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "age"])
    writer.writerow({"name": name, "age": age})




#with open("user_data.csv") as file:
  #  for line in sorted(file):
 #       names.append(line.rstrip())


"""for name in sorted(names, reverse=True):
    print(f"Hello, {name}")"""
"""students = []

with open("user_data.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        students.append({"name": row["name"], "age": row["age"]})





for student in sorted(students, key=lambda student: student["name"]):
    print(f"{student['name']} is {student['age']} years old.")"""

