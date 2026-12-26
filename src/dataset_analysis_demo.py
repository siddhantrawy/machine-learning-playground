# import pandas as pd

# data = {
#     "age": [22, 25, 30, 35, 40],
#     "salary": [25000, 35000, 50000, 70000, 90000],
#     "purchased": [0, 0, 1, 1, 1]
# }

# df = pd.DataFrame(data)

# print("Data Frame")
# print(df)

# X = df[["age", "salary"]]
# y = df["purchased"]

# print("Featured")
# print(X)
# print("Target")
# print(y)

# print(df.shape)
# print(df.info())
# print(df.describe())



import pandas as pd

data = {
    "marks": [85, 90, 78, 92, 88],
    "attendance": [0.9, 0.95, 0.85, 0.98, 0.92],
    "passed": [1, 1, 0, 1, 1],
    "gender": ["M", "F", "M", "F", "M"],
    "grade": ["A", "A", "B", "A", "A"]
}

df = pd.DataFrame(data)
print("Data Frame")
print(df)

X = df[["marks", "attendance"]]
y = df["passed"]

print("Features")
print(X)
print("Target")
print(y)

print(df.shape)
print(df.info())
print(df.describe())
print(df["gender"].value_counts())
print(df["grade"].value_counts())

