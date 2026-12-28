import pandas as pd

# Getting data from a .csv file (defult saperater is ',' so you need to specify the saperater if you are using a different type of file)
df1 = pd.read_csv(r"A:\All python files\python library\pandas\data_files\countries of the world (1).csv" )

# print(df1)

df2 = pd.read_csv(r"A:\All python files\python library\pandas\data_files\countries of the world.txt" , sep='\t' )

# print(df2)


# How to get data from a .txt file properly (defult saperater is "\t" so you need to specify if you are using a different type of file)
df3 = pd.read_table("A:\All python files\python library\pandas\data_files\countries of the world.txt")

# print(df3)

df4 = pd.read_table("A:\All python files\python library\pandas\data_files\countries of the world (1).csv" , sep=",")

# print(df4)


# How to read a json file
df5 = pd.read_json("A:\All python files\python library\pandas\data_files\json_sample.json" )

# print(df5)


# How to read a excel file
df6 = pd.read_excel(r"A:\All python files\python library\pandas\data_files\world_population_excel_workbook.xlsx" , sheet_name='Sheet1')

# print(df6)

pd.set_option('display.max.rows' , 235)
pd.set_option('display.max.columns' , 40)

print(df6.info())
print(df6.shape)
print(df6.head(10))
print(df6.tail(10))
print(df6['Rank'])
print(df6.loc[43])
print(df6.iloc[224])