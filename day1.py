import pandas as pd
df = pd.read_csv("students.csv")
print("BEFORE CLEANING")
print(df)
print("\nMissing values:")
print(df.isnull().sum())
print("\nDuplicate rows:")
print(df.duplicated().sum())
# Cleaning
df.drop_duplicates(inplace=True)
df.loc[df['Age'] > 100, 'Age'] = 22
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['Marks'] = df['Marks'].fillna(df['Marks'].mean())
df['City'] = df['City'].str.lower().str.capitalize()
print("\nAFTER CLEANING")
print(df)
df.to_csv("cleaned.csv", index=False)
print("\nSaved cleaned.csv")