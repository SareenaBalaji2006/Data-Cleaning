import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ----------------------------
# 1. Load data
# ----------------------------
df = pd.read_csv("raw_data.csv")

print("Original Data:")
print(df)

# ----------------------------
# 2. Handle missing values
# ----------------------------
df['Age'].fillna(df['Age'].mean(), inplace=True)
df['Salary'].fillna(df['Salary'].mean(), inplace=True)
df['Name'].fillna("Unknown", inplace=True)

# ----------------------------
# 3. Remove duplicates
# ----------------------------
df.drop_duplicates(inplace=True)

# ----------------------------
# 4. Fix data types
# ----------------------------
df['Age'] = df['Age'].astype(int)
df['Salary'] = df['Salary'].astype(int)

# ----------------------------
# 5. Cleaned data
# ----------------------------
print("\nCleaned Data:")
print(df)

# ----------------------------
# 6. Save cleaned dataset
# ----------------------------
df.to_csv("cleaned_data.csv", index=False)

# ----------------------------
# 7. REPORT GENERATION
# ----------------------------
print("\nREPORT SUMMARY")
print("- Total Records:", len(df))
print("- Average Salary:", df['Salary'].mean())
print("- Average Age:", df['Age'].mean())

# ----------------------------
# 8. VISUAL REPORT
# ----------------------------
plt.figure(figsize=(6,4))
sns.barplot(x='Department', y='Salary', data=df)
plt.title("Salary Distribution by Department")
plt.show()

plt.figure(figsize=(6,4))
sns.histplot(df['Age'], bins=5)
plt.title("Age Distribution")
plt.show()

print("\nAutomation Completed Successfully!")