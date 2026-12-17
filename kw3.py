# Рослякова Мария БИ252

import pandas as pd

df = pd.read_csv('dirty_customers.csv')
df.info()
print(df.head())
print(df.describe(include='all'))
print(df.isna().sum())
print(df.duplicated().sum())

df['age'] = pd.to_numeric(df['age'], errors='coerce')
df['order_amount'] = pd.to_numeric(df['order_amount'], errors='coerce')

df.loc[(df['age'] < 1) | (df['age'] > 100), 'age'] = None
df['age'] = df['age'].fillna(df['age'].median()).round().astype(int)

df.loc[(df['order_amount'] < 0), 'order_amount'] = None
df['order_amount'] = df['order_amount'].fillna(df['order_amount'].median())

df['email'] = df['email'].str.strip()
df.loc[df['email'].str.lower().isin(['n/a', '-', 'none', 'null', '?', '']), 'email'] = 'не указан'

df.loc[~df['email'].str.match(r'^[^@\s]+@[^@\s]+\.[^@\s]+$', na=False), 'email'] = 'не указан'

df['notes'] = df['notes'].fillna('')

df['full_name'] = df['full_name'].str.strip().str.title()

df['account_status'] = df['account_status'].str.strip().str.lower()

print(df['country'].value_counts(dropna=False))
df["country"] = df["country"].str.strip().str.lower()

df["country"] = df["country"].replace({
    "uk": "united kingdom",
    "usa": "united states",
    "u.s.a.": "united states",
})
print(df["country"].value_counts(dropna=False))

print(df['signup_date'].head(20))
df['signup_date'] = pd.to_datetime(df['signup_date'], format='mixed', errors='coerce')

print(df['customer_id'].duplicated().sum())
df = df.drop_duplicates(subset='customer_id')
print(df['customer_id'].duplicated().sum())

df = df.drop(columns=['unused_flag'])


print(df[['age', 'order_amount', 'email', 'notes', 'full_name', 'account_status']].head(20).to_string(index=False))

df.info()
print(df.isna().sum())
print(df.duplicated().sum())

