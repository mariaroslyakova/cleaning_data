# Рослякова Мария ББИ252

import pandas as pd
from scipy.stats import chi2_contingency

df = pd.read_csv("StudentsPerformance.csv")

print(df.shape)
print(df.dtypes)
print(df.head())

math_score = df["math score"]


print("Среднее:", math_score.mean())
print("Медиана:", math_score.median())
print("Мода:", math_score.mode().iloc[0])
print("Дисперсия:", math_score.var())
print("Стандартное отклонение:", math_score.std())
print("Размах:", math_score.max() - math_score.min())
print("Межквартильный размах:", math_score.quantile(0.75) - math_score.quantile(0.25))
print("Асимметрия:", math_score.skew())
print("Эксцесс:", math_score.kurt())


print("Корреляция математики и чтения:", df["math score"].corr(df["reading score"]))
print("Корреляция математики и письма:", df["math score"].corr(df["writing score"]))
print("Корреляция чтения и письма:", df["reading score"].corr(df["writing score"]))

table = pd.crosstab(df["gender"], df["lunch"])
print(table)
result = chi2_contingency(table)

chi2 = result.statistic
p = result.pvalue

print("Хи-квадрат:", chi2)
print("p-value:", p)
