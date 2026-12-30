import pandas as pd
df = pd.read_csv('data/Superstore_dataset.csv', encoding="cp1252")

def explore_dataset():
    print(df.head())
    print(df.columns)
    print(df.shape) # 9994 21
    print(df.dtypes)
    print(df.info())

    #missing values
    print('Missing values')
    print(df.isnull().sum()) #no missing values
    print()

    #Check whether duplicate rows exist
    print('Duplicated rows: ', df.duplicated().sum()) #no duplicates

    #min and max
    print('Min sales: ', df['Sales'].min())
    print('Max sales: ', df['Sales'].max())
    print()
    print('Min profit: ', df['Profit'].min())
    print('Max profit: ', df['Profit'].max())
    print()
    # Unique values in Category and Ship Mode
    print('Categories: ', df['Category'].unique())
    print()
    print('Ship Mode: ', df['Ship Mode'].unique())
    print()