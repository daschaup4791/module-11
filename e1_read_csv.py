import csv

# Printing the data from the csv file
print('\nPrinting the data from the csv file')
with open('data.csv', 'r') as file:
  csv_reader = csv.reader(file)
  headers = next(csv_reader)
  print(headers)
  for row in csv_reader:
    print(row)

# Storing the data from the csv file in a list
print('\nStoring the data from the csv file in a list')
data = []
with open('data.csv', 'r') as file:
  csv_reader = csv.reader(file)
  for row in csv_reader:
    data.append(row)

print(data)

# Storing the data from the csv file in a dictionary
print('\nStoring the data from the csv file in a dictionary')
data = []
with open('data.csv', 'r') as file:
  csv_reader = csv.DictReader(file)
  for row in csv_reader:
    data.append(row)

print(data)
