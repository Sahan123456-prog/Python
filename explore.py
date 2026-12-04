import numpy as np
import pandas as pd

df = pd.read_csv('titanic.csv', sep=',')
print(df.head())

df['Travelalone'] = np.where(
    (df['SibSp'] + df['Parch']) > 0,
    0, 1
).astype('uint8')

print(df.describe())

print(df['Travelalone'])

df1 = df.drop(['PassengerId', 'Name', 'Ticket', 'Cabin'], axis=1)

print(df1.head())

df1.isna().sum()

print(df1.isna().sum())

df1['Age'] = df1['Age'].fillna(df1['Age'].median(skipna=True))

print(df1.head())

df_titanic = pd.get_dummies(
    df1, columns=['Pclass', 'Embarked', 'Sex'], drop_first=True,
    dtype=int
)
print(df_titanic.head())

df1.info()