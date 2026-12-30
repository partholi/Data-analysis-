import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df1 = pd.read_csv(r'A:\All python files\python library\pandas\data_files\Ice Cream Ratings.csv')

df2 = df1.set_index('Date')

print(plt.style.available)
plt.style.use('classic')



# line chart/plot
visualization1 = df2.plot(kind = 'line' , title = 'Ice Cream Ratings' , xlabel = 'Daily Rating' , ylabel = 'Scores')
plt.show()

# Bar chart (stacked , unstacked , horizontal , virtiical)
# visualization2 = df2.plot(kind = 'bar' , stacked = True)
# visualization3 = df2['Flavor Rating'].plot(kind = 'bar' , stacked = True)
visualization4 = df2.plot.barh( stacked = True)


# Scatter plot
visualization5 = df2.plot.scatter(x = 'Texture Rating' , y = 'Overall Rating' , s = 100 , c = 'red')# s changes the size of dots  , c changes the colur of the dot


# Histograms
visualization6 = df2.plot.hist(bins = 50)


# Box plot
visualization7 = df2.boxplot()


# Area plot
visualization8 = df2.plot.area(figsize = (10 , 5))


# Pie chart
visualization19 = df2.plot.pie(y = 'Flavor Rating', figsize = (10,7))

# plt.close('all')
# plt.show()


