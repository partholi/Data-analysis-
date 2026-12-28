import pandas as pd

pd.set_option('display.max.columns', 8)


df1 = pd.read_csv(r"A:\All python files\python library\pandas\data_files\world_population.csv")


ranK_below_10 = df1[df1['Rank'] <= 10]
# print(ranK_below_10)

specific_countries = ['Bangladesh' , 'Brazil']
specific_data = df1[df1['Country'].isin(specific_countries)]


contains_data = df1[df1['Country'].str.contains('United')]

# print(contains_data)




df2 = df1.set_index('Country')

# searches in columns
selected_columns = df2.filter(items=['Continent' , 'CCA3'] , axis = 1)
# print(selected_columns)

# searches in rows
selected_rows = df2.filter(items=['Afghanistan'] , axis = 0)
filtering_rows = df2.filter(like = 'United' , axis = 0)
# print(selected_rows)
# print(filtering_rows)

# loc and iloc
# loc looks for the raw string
loc_search = df2.loc['United States']
# iloc looks for its integer location
iloc_search = df2.iloc[3]

# print(loc_search)

# print(iloc_search)


# sorting 
sorted_data_by_rank = df1[df1['Rank'] < 10].sort_values(by= "Rank" , ascending=True)

sorted_data = df1[df1['Rank'] < 10].sort_values(by=['Continent' , 'Country'] , ascending=[False , True])

print(sorted_data_by_rank)
# print(sorted_data)
