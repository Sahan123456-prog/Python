import numpy as np
import pandas as pd

from sklearn.preprocessing import MinMaxScaler, StandardScaler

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

x = df_titanic.drop(['Survived'], axis=1)
y = df_titanic['Survived']

print(x.head())
print(y.head())

trans_MM = MinMaxScaler()
trans_SS = StandardScaler()

df_MM = trans_MM.fit_transform(x)

df_MM = pd.DataFrame(
    df_MM,
    columns = x.columns
)

print(df_MM.head())

df_SS = trans_SS.fit_transform(x)

df_SS = pd.DataFrame(
    df_SS,
    columns = x.columns
)

print(df_SS.head())

df1.info()