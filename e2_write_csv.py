import csv

# Basic writing syntax
data = [
  ['Alice', 30],
  ['Bob', 25],
  ['Charlie', 35]
]
with open('basic-output.csv', 'w', newline='') as file:
  csv_writer = csv.writer(file)
  for row in data:
    csv_writer.writerow(row)

# Writing from a list
data = [
  ['Name', 'Age'],
  ['Alice', 30],
  ['Bob', 25],
  ['Charlie', 35]
]
with open('list-output.csv', 'w', newline='') as file:
  csv_writer = csv.writer(file)
  csv_writer.writerows(data)

# Writing from a dictionary
data = [
  {'Name': 'Alice', 'Age': 30},
  {'Name': 'Bob', 'Age': 25},
  {'Name': 'Charlie', 'Age': 35}
]
with open('dict-output.csv', 'w', newline='') as file:
  fieldnames = ['Name', 'Age']
  csv_writer = csv.DictWriter(file, fieldnames=fieldnames)
  csv_writer.writeheader()
  csv_writer.writerows(data)
