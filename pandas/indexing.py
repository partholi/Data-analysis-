import pandas as pd

pd.set_option('display.max.columns' , 10)

# you can set your index when reading the file
df = pd.read_csv(r"A:\All python files\python library\pandas\data_files\world_population.csv" , index_col = "Country")

# you can reset the index to default
df.reset_index(inplace=True)

# you can set the index after reading the file
df.set_index('Country' , inplace=True)

# print(df)
# print(df)


# loc and iloc

locating_data = df.loc['Albania']
locating_data_with_iloc = df.iloc[1]

# print(locating_data)
# print(locating_data_with_iloc)


# muly indexing

df.reset_index(inplace=True)

df.set_index(['Continent','Country'] , inplace= True)

sorted_index = df.sort_index()
pd.set_option('display.max.rows' , 23)

# print(sorted_index)

locating_angola = df.loc['Africa','Angola']
# print(locating_angola)

locating_with_iloc = df.iloc[1]
print(locating_with_iloc)