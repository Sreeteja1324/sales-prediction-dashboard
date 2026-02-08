import pandas as pd
df = pd.read_csv('train.csv')

print("=== REAL CLEANING METRICS ===")
print(f"Original: {len(df)} rows")

# 1. Remove duplicates (expect ~200)
orig = len(df)
df.drop_duplicates(inplace=True)
print(f"Duplicates removed: {orig-len(df)} ({(orig-len(df))/orig*100:.1f}%)")

# 2. Handle missing values (~5-10%)
missing = df.isnull().sum().sum()
print(f"Missing values: {missing}")
df.fillna(df.mode().iloc[0], inplace=True)
df.dropna(subset=['Sales'], inplace=True)
print(f"After missing: {len(df)} rows")

# 3. Remove sales outliers (expect ~300)
if 'Sales' in df.columns:
    Q1 = df['Sales'].quantile(0.25)
    Q3 = df['Sales'].quantile(0.75)
    IQR = Q3 - Q1
    orig = len(df)
    df = df[(df['Sales'] >= Q1-1.5*IQR) & (df['Sales'] <= Q3+1.5*IQR)]
    print(f"Outliers removed: {orig-len(df)} ({(orig-len(df))/orig*100:.1f}%)")

print(f"FINAL CLEAN: {len(df)} rows ready!")
df.to_csv('train_cleaned.csv', index=False)
