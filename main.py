import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

data = pd.read_csv('gapminder(2007).csv')

print(data.head())
data.info()
print(data.isnull().any())

sns.scatterplot(x='gdp_cap', y='life_exp', data=data)
plt.show()

sns.scatterplot(x='gdp_cap', y='life_exp', hue='continent', data=data)
plt.show()

sns.scatterplot(x='gdp_cap', y='life_exp', hue='continent', size='population', sizes=(20, 1000), alpha=0.7, data=data)
plt.show()

sns.heatmap(data.select_dtypes(include='number').corr(), annot=True)
plt.show()

sns.relplot(data=data, x='gdp_cap', y='life_exp', col='continent', col_wrap=3, height=3)
plt.show()

sns.pairplot(data=data, hue='continent')
plt.show()