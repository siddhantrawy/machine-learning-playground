import pandas as pd

df = pd.read_csv("datasets/iris.csv")
# print(df.head())
#

# print column names
# print(df.columns)
# what is this? Index(['5.1', '3.5', '1.4', '0.2', 'Iris-setosa'], dtype='str')
# 5.1, 3.5, 1.4, 0.2 are the feature values for the first row of the dataset, and 'Iris-setosa' is the class label for that row. The column names are not descriptive, which can make it difficult to understand the data. It would be better to rename the columns to something more meaningful, such as 'sepal_length', 'sepal_width', 'petal_length', 'petal_width', and 'species'.
# how to rename columns in pandas dataframe
df.columns = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width', 'species']
# print(df.columns)
print(df.head())
