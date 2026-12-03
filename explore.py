import numpy as np
import pandas as pd

df = pd.read_csv('titanic.csv', sep=',')
print(df.head())

df.describe()

df.info()