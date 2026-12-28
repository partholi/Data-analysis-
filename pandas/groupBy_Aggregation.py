import pandas as pd

pd.set_option('display.max.columns' , 10)

df = pd.read_csv(r"A:\All python files\python library\pandas\data_files\Flavors.csv")

# print(df)

grouped_data = df.groupby('Base Flavor')

mean_data = grouped_data.mean(numeric_only=True)
# print(mean_data)


# or you can do this

grouped_data_by_mean = df.groupby('Base Flavor').mean(numeric_only=True)
# print(grouped_data_by_mean)

# some populear aggregation

# print(df.groupby('Base Flavor').count())
# print(df.groupby('Base Flavor').min())
# print(df.groupby('Base Flavor').max())
# print(df.groupby('Base Flavor').sum(numeric_only=True))

# you can perform multiple aggregation on one or more columns 
# print(df.groupby('Base Flavor').agg({'Flavor Rating' : ['mean' , 'max' , 'min'  , 'sum' ,'count'] , 'Texture Rating' : ['mean' , 'max' , 'min'  , 'sum' ,'count']}))

# you can groupby multiple columns
# print(df.groupby(['Base Flavor' , 'Liked']).mean(numeric_only=True))
    # you can also do it with multiple aggregation
# print(df.groupby(['Base Flavor' , 'Liked']).agg({'Flavor Rating' : ['mean' , 'max' , 'min'  , 'sum' ,'count']}))


# describe is a function which shows many aggregation alltogether
print(df.groupby('Base Flavor').describe())