import pandas as pd


df1 = pd.read_csv(r'A:\All python files\python library\pandas\data_files\LOTR.csv')
print(df1)

df2 = pd.read_csv(r'A:\All python files\python library\pandas\data_files\LOTR 2.csv')
print(df2)


#  MEARGE FUNCTIONS


# inner join
innerjoin_df = df1.merge(df2 , how = 'inner' , on = ['FellowshipID' , 'FirstName'])
# print(innerjoin_df)

# outer join
outerjoin_df = df1.merge(df2 , how = 'outer' )
# print(outerjoin_df)

# left join
leftjoin_df = df1.merge(df2 , how = 'left')
# print(leftjoin_df)

# right join
rightjoin_df = df1.merge(df2 , how = 'right')
# print(rightjoin_df)

# cross join
crossjoin_df = df1.merge(df2 , how = "cross")
# print(crossjoin_df)


# JOIN FUNCTION

joined_df = df1.join(df2 , on = 'FellowshipID' , how = 'outer' , lsuffix = '_left' , rsuffix= '_right')
# print(joined_df)

df3 = df1.set_index('FellowshipID').join(df2.set_index('FellowshipID'),  how = 'outer' , lsuffix="_left" , rsuffix='_right')

# print(df3)



# CONCATENATE FUNCTION

concatenated_df = pd.concat([df1,df2])
# print(concatenated_df)

# inner concatenate
inner_concat_df_with_join = pd.concat([df1,df2] , join = 'inner')
# print(inner_concat_df_with_join)

# outer concatenate
outer_concat_df_with_join = pd.concat([df1,df2] , join = 'outer')
# print(outer_concat_df_with_join)

# axis

outer_concat_df_with_join_axis = pd.concat([df1,df2] , join = 'outer' , axis=1)
# print(outer_concat_df_with_join_axis)



