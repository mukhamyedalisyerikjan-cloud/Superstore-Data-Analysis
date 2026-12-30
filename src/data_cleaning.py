
import pandas as pd
df = pd.read_csv('data/Superstore_dataset.csv', encoding="cp1252")

def clean():
    #convert str into date(Order Date)
    df['Order Date'] = pd.to_datetime(df['Order Date'])

    #convert str into date(Ship Date)
    df['Ship Date'] = pd.to_datetime(df['Ship Date'])

    #Conver Postal Code into a str
    df['Postal Code'] = df['Postal Code'].astype('str')

    
    print(df['Quantity'].describe())
    print(df['Discount'].describe())

    print('Percentage of Negative Profit:', df[df['Profit'] < 0].shape[0] / df['Profit'].shape[0] * 100)
clean()