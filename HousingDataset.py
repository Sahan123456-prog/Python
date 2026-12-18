import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm
from sklearn import datasets

from sklearn.datasets import fetch_california_housing
housing = fetch_california_housing()

housing_df = pd.DataFrame(data = housing.data, columns = housing.feature_names)

housing_df['HousePrice'] = housing.target

housing_df.head()

print(housing_df.head())

housing_df.describe()

print(housing_df.describe())

print(housing_df.isna().sum())

sns.pairplot(housing_df, height=3)
plt.suptitle('Pairplot of Features against HousePrice', y=1.02)
plt.show()
housing_df.plot (
    kind = "scatter",
    x = "Longitude",
    y = "Latitude",
    alpha = 0.4,
    s = housing_df['Population']/100,
    label = "Population",
    c = "HousePrice",
    cmap = "jet",
    colorbar = True,
    figsize = (10, 8)
)
plt.show()

corr = housing_df.corr()
plt.figure(figsize = (10, 8))
sns.heatmap (
    corr,
    annot = True,
    cmap = "coolwarm",
    fmt = ".2f",
    linewidth = 0.5
)
corr["HousePrice"].abs().sort_values(ascending = False)
medinc = housing_df['MedInc']
houseprice = housing_df['HousePrice']
plt.figure(figsize = (8, 6))
plt.scatter(medinc,houseprice, alpha = 0.5, color = 'blue')
plt.title('Scatter Plot of MedInc vs HousePrice')
plt.xlabel('MedInc')
plt.ylabel('HousePrice')
plt.grid(True)
plt.show()

from statsmodels.stats.outliers_influence import variance_inflation_factor
housing_df_vif = housing_df.drop('HousePrice', axis = 1)
housing_df_vif = housing_df_vif.apply(pd.to_numeric, errors = 'coerce')
vif_data = pd.DataFrame()
vif_data["Feature"] = housing_df_vif.columns
vif_data["VIF"] = [
    variance_inflation_factor(housing_df_vif.values, i)
    for i in range(len(housing_df_vif.columns))
]
print(vif_data)

housing_df = housing_df.drop(['Latitude', 'Longitude'], axis = 1)

cols_to_convert = ['MedInc', 'HouseAge', 'AveRooms', 'AveBedrms', 'Population', 'AveOccup']

housing_df[cols_to_convert]  = housing_df[cols_to_convert].apply(pd.to_numeric, errors = 'coerce')
housing_df['HousePrice'] = pd.to_numeric(housing_df['HousePrice'], errors = 'coerce')
X = sm.add_constant(housing_df.drop('HousePrice', axis = 1))
y = housing_df['HousePrice']
model = sm.OLS(y, X).fit()
print(model.summary())

residuals = model.resid
plt.figure(figsize = (10, 5))
plt.subplot(1, 2, 1)
sns.histplot(residuals, kde = True)
plt.title('Residuals Distribution')

plt.subplot(1, 2, 2)
plt.scatter(model.predict(X), residuals)
plt.axhline(y = 0, color = 'red', linestyle = '--')
plt.title("Residuals vs Predicted")

plt.ylabel("Residuals")

plt.show()

print("Model coefficients: \n", model.params)

from sklearn.metrics import mean_squared_error, r2_score

predictions = model.predict(X)

print("R square Score: ", r2_score(y, predictions))

print("MSE: ", mean_squared_error(y, predictions))