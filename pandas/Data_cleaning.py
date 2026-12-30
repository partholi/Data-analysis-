import pandas as pd

pd.set_option('display.max.columns' , 10)
df = pd.read_excel(r'A:\All python files\python library\pandas\data_files\Customer Call List.xlsx')

# Removing Duplicates from the Data
df = df.drop_duplicates()
df = df.drop(columns='Not_Useful_Column')


# Fixing the string columns with strip

# df['Last_Name'] = df['Last_Name'].str.lstrip('...')
# df['Last_Name'] = df['Last_Name'].str.lstrip('/')
# df['Last_Name'] = df['Last_Name'].str.rstrip('_')
# df['First_Name'] = df['First_Name'].str.strip()

df['Last_Name'  ] = df['Last_Name' ].str.strip('123,./_| ')

# print(df)




# Fixing the Numbers columns 

# df['Phone_Number'] = df['Phone_Number'].str.replace('[^a-zA-Z0-9]' , '' , regex=True)

# df['Phone_Number'] = df['Phone_Number'].apply(lambda x: str(x))

# df['Phone_Number'] = df['Phone_Number'].apply(lambda x:  x[0:3] + "-" + x[3:6] + '-' + x[6:10] if len(x) > 9 else '')

# YOOO I reduced these 3 lines to this one line

df['Phone_Number'] = df['Phone_Number'].str.replace('[^a-zA-Z0-9]' , '' , regex=True).apply(lambda x:  x[0:3] + "-" + x[3:6] + '-' + x[6:10] if len(str(x)) > 9 else '')

# print(df)


# FIXING UP THE ADDRESS COLUMN

df[["Street Address" , 'State' , 'Zip-Code']] = df["Address"].str.split(',' , n = 2 , expand = True)

# could use this for loop if want to remove all the None's in the state and zip-code column
# for col in ["State" , "Zip-Code"]:
    # df[col] = df[col].map(lambda x: '' if x is None else x)

print(df)



# FIXING THE PAYING COUSTOMET COLUMN AND DO_NOT_CONTACT COLUMN
df = df.replace(r'(?i)^n/?a$', pd.NA, regex=True).fillna('')

df['Paying Customer'] = df['Paying Customer'].str.replace(r'(?i)\bY\b','Yes', regex = True)
df['Paying Customer'] = df['Paying Customer'].str.replace(r'(?i)\bn\b','No' , regex = True)

df['Do_Not_Contact'] = df['Do_Not_Contact'].str.replace(r'(?i)\bY\b','Yes', regex = True)
df['Do_Not_Contact'] = df['Do_Not_Contact'].str.replace(r'(?i)\bn\b','No' , regex = True)


# print(df)



# Removing rows via 'Do_Not_Contact' , "Phone_Number" column

for x in df.index:
    if df.loc[x,'Do_Not_Contact'] == 'Yes':
        df.drop(x , inplace=True)

for x in df.index:
    if df.loc[x , 'Phone_Number'] == '':
        df.drop(x , inplace=True)


# FIXING INDEX

df = df.reset_index(drop=True)

print(df)

