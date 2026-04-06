import pandas as pd

# Load CSV file into a Pandas DataFrame
df = pd.read_csv('data.csv')
print(df)

# Write the DataFrame to a CSV file
df.to_csv('output.csv', index=False) # Set index=False to exclude the DataFrame index from the output

# write a list to a csv file
data = [
  {'Name': 'Alice', 'Age': 30},
  {'Name': 'Bob', 'Age': 25},
  {'Name': 'Charlie', 'Age': 35}
]

headers = ['Name', 'Age']
df = pd.DataFrame(data, columns=headers)
df.to_csv('output-construct.csv', index=False)