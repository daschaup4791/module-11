import pandas as pd

# Read the CSV file into a DataFrame
df = pd.read_csv('data.csv')

# Convert 'Age' and 'Salary' columns to integers
df['Age'] = df['Age'].astype(int)
df['Salary'] = df['Salary'].astype(int)

# Calculate the average age
print('\nCalculating the average age')
average_age = df['Age'].mean()
print(f"Average Age: {average_age}")

# Filter individuals under 30 years old
print('\nFiltering individuals under 30 years old')
filtered_data = df[df['Age'] < 30]
print(filtered_data)

# Increase the salary of individuals by 10%
df['New Salary'] = (df['Salary'] * 1.1).round()

print('\nIncreasing the salary of individuals by 10%')
for index, row in df.iterrows():
    print(f"{row['Salary']} -> {row['New Salary']}")

print(f"Current total Salaries: {df['Salary'].sum()}")
print(f"New total Salaries: {df['New Salary'].sum()}")

# idxmin and idxmax
min_salary = df['Salary'].idxmin()
print(f'\nIndividual with the lowest salary: {df.loc[min_salary]}')
max_salary = df['Salary'].idxmax()
print(f'Individual with the highest salary: {df.loc[max_salary]}')

# Convert the DataFrame to a NumPy array
data = df.to_numpy()
print(type(data))