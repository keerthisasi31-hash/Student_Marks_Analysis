import pandas as pd
import numpy as np
data = {
    "Student ID": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],

    "Student Name": [
        "Anu",
        "Priya",
        "nivi",
        "Rahul",
        "thenu",
        "Arun",
        "push",
        "gayu",
        "kavi",
        "Abi"
    ],

    "Marks": [85, 77, 78, 92, 95, 99, 88, 67, 75, 95]
}
df = pd.DataFrame(data)
print("Student Data:")
print(df)
marks = np.array(df["Marks"])
print("\nAverage Marks:", np.mean(marks))
print("Highest Marks:", np.max(marks))
print("Lowest Marks:", np.min(marks))
print("Total Marks:", np.sum(marks))
df["Result"] = np.where(df["Marks"] >= 50, "Pass", "Fail")
print("\nUpdated Data:")
print(df)
df.to_csv("students.csv", index=False)

print("\nData saved to students.csv")
new_df = pd.read_csv("students.csv")
print("\nReading Data from CSV:")
print(new_df)