#1: Boolean filter is a way to filter data by asking a question that returns True or False for each row. For example, if you want to filter the rows where the region is 'South', you can create a boolean filter like this: df['region'] == 'South'. This will return a Series of True/False values for each row, which you can then use to filter the DataFrame.
#2: The difference is that df["revenue"] returns a series  while df[["revenue"]] returns a DataFrame. The distinction matters when performing operations that expect a DataFrame rather than a Series, such as when you want to keep the data structure consistent for further analysis or when you need to select multiple columns.
#3: The reason I chose pandas for this task was because it allows me to work with large datasets and automate reptitive tasks, making it quicker and more efficent to use than excel.

print("Exercise 1")

import pandas as pd  # type: ignore[reportMissingImports]
df = pd.read_csv("retail_sales.csv")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

print("Exercise 2")
south = df[df['region'] == 'South']
print(len(south))
print(south.head())

print("Exercise 3")

top_5 = df.sort_values('revenue', ascending=False).head(5)
print(top_5)

print("Exercise 4")
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]
print(len(big_south))
print(big_south.head())

print("Exercise 5")
df['per_unit'] = df['revenue'] / df['quantity']
print(df.head())
print(df['per_unit'].mean())

print("Exercise 6")
print(df['region'].unique())
print(df['region'].value_counts())

print("Exercise 7")
df_subset = df[['region', 'revenue', 'quantity']]
print(df_subset.shape)

print("Exercise 8")
df.to_csv('explore_lab13.csv', index=False)
