import csv

data = []
with open('data.csv', 'r') as file:
  csv_reader = csv.DictReader(file)
  for row in csv_reader:
    data.append(row)

# Convert 'Age' values to integers
for row in data:
  row['Age'] = int(row['Age'])
  row['Salary'] = int(row['Salary'])

# Calculate the average age
print('\nCalculating the average age')
ages = [row['Age'] for row in data]
average_age = sum(ages) / len(ages)
print(f"Average Age: {average_age}")

# Filter individuals under 30 years old
print('\nFiltering individuals under 30 years old')
filtered_data = [row for row in data if row['Age'] < 30]
for row in filtered_data:
  print(row)

# Increase the salary of individuals by 10%
print('\nIncreasing the salary of individuals by 10%')
for row in data:
  row['New Salary'] = round(row['Salary'] * 1.1)

for row in data:
  print(f"{row['Salary']} -> {row['New Salary']}")

print(f"Current total Salaries: {sum([row['Salary'] for row in data])}")
print(f"New total Salaries: {sum([row['New Salary'] for row in data])}")