import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("iris.csv")

# Display first 5 rows
print("===== FIRST 5 ROWS =====")
print(df.head())

# Dataset information
print("\n===== DATASET INFO =====")
print(df.info())

# Check missing values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# Check duplicate rows
print("\n===== DUPLICATE ROWS =====")
print(df.duplicated().sum())

# Remove duplicates
df = df.drop_duplicates()

# Save cleaned dataset
df.to_csv("iris_cleaned.csv", index=False)

# Summary statistics
print("\n===== SUMMARY =====")
print(df.describe())

# Scatter Plot
plt.figure(figsize=(8,5))
plt.scatter(df["sepal.length"], df["petal.length"])
plt.title("Sepal Length vs Petal Length")
plt.xlabel("Sepal Length")
plt.ylabel("Petal Length")
plt.grid(True)
plt.show()

# Histogram
plt.figure(figsize=(8,5))
plt.hist(df["sepal.length"], bins=10)
plt.title("Distribution of Sepal Length")
plt.xlabel("Sepal Length")
plt.ylabel("Frequency")
plt.grid(True)
plt.show()

print("\n✅ Assignment 1 Completed Successfully!")