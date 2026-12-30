# EDA(Exploratory Data Analysis)

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import time


# Just a teporaty way to see the table clearly terminal is so ass
import dtale
# d = dtale.show(df, host="localhost", open_browser=False)
# d.open_browser()
# input("Press Enter to stop D-Tale...")


pd.set_option('display.max_columns', None)      # show every column
pd.set_option('display.max_rows', 50)          # show up to 50 rows
pd.set_option('display.width', 1000)           # prevent awkward line wrapping
pd.set_option('display.max_colwidth', 40)

pd.set_option('display.float_format' ,lambda x: '%.2f' % x)

df = pd.read_csv(r"A:\All python files\python library\pandas\data_files\world_population.csv")

# How to show some usefull information need for EDA

# print(df.info())
# print(df.describe())
# print(df.isnull().sum())
# print(df.nunique())
# print(df.sort_values(by = "2022 Population" , ascending=False).head(10))
# print(df.corr(numeric_only=True))
# visualizing the correlation data
sns.heatmap(df.corr(numeric_only=True), annot = True) # How closely they are related to each other
plt.rcParams['figure.figsize'] = (30 ,6)
# plt.show()




# GROPING ON CONTINENT

# print(df.groupby("Continent").mean(numeric_only=True).sort_values(by="2022 Population" , ascending=False).transpose())
# print(df[df['Continent'].str.contains('Oceania')])

# visualize the 
# print(df.columns)
df2 = df.groupby("Continent")[df.columns[12:4:-1]].mean(numeric_only=True).sort_values(by="2022 Population" , ascending=False).transpose()

# line plot
plt.close("all")
df2.plot()
# plt.show()

# Box plot
plt.close("all")
df.boxplot()
# plt.show()

print(df.select_dtypes(include = 'object'))
print(df.select_dtypes(include = 'number'))
print(df.select_dtypes(include = 'float'))