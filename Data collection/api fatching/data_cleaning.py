import pandas as pd
import dtale
import json
import ast


# d = dtale.show(df, host="localhost", open_browser=False)
# d.open_browser()
# input("Press Enter to stop D-Tale...")

pd.set_option("display.max.column" , None)
pd.set_option('display.width', 150) 
pd.set_option('display.float_format' , lambda x: "%.5f" % x)

df = pd.read_csv(r"A:\All python files\crypto.csv")

# print(df)
# print(df.info())

# df1 = df[df["cmc_rank"] == 1]
# data = df1['tags'][0]
# print(data)

# df1 = df[df["cmc_rank"] == 1]
# data = df1['quote']
# fixed_data = ast.literal_eval(data)
# print(fixed_data)


df['quote'] = df['quote'].apply(ast.literal_eval)

# quote_df = df['quote'].apply(lambda x: x[0])
df['quote'] = df['quote'].apply(lambda x: x[0])


quote_df = pd.json_normalize(df['quote'])


# quote_df.columns = ['quote.' + col for col in quote_df.columns] # with loop
quote_df.columns = list(map(lambda x :  'quote.' + x , quote_df.columns) ) # with lambda function


df = pd.concat([df.drop(columns=['quote']), quote_df], axis=1)

print(df)

# df.groupby('name')