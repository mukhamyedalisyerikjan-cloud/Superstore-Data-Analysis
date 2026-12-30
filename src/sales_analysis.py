import pandas as pd
def analysis():
    df = pd.read_csv('data/Superstore_dataset.csv', encoding="cp1252")

    sales = df['Sales'].sum()
    print(f'1. Total Sales: ${sales}')

    profit =  df['Profit'].sum()
    print(f'2. Total Profit: ${profit}')

    profit_margin = profit / sales * 100
    print(f'3. Profit Margin: ${profit_margin}')

    uniq_orderid = df['Order ID'].nunique()
    print(f'4. Number of unique Order IDs: {uniq_orderid}')

    avg_profit_order = profit / uniq_orderid
    print(f'5. Average Profit per Order: ${avg_profit_order}')

    avg_sales_order = sales / uniq_orderid
    print(f'6. Average Sales per Order: ${avg_sales_order}')
    print()
    print(df.groupby('Category')['Sales'].sum())
    print()
    print(df.groupby('Category')['Profit'].sum())
    print()

    print('Profit Margin for each', df.groupby('Category')['Profit'].sum() / df.groupby('Category')['Sales'].sum()  * 100)
    print()

    print('Total Profit of', df.groupby('Sub-Category')['Profit'].sum().sort_values(ascending=False))
    print()
    print('Total Sales of', df.groupby('Sub-Category')['Sales'].sum().sort_values(ascending=False))
    print()

    sub_category_profit_margin = df.groupby('Sub-Category')['Profit'].sum() / df.groupby('Sub-Category')['Sales'].sum() * 100
    print('Profit Margin of', sub_category_profit_margin)

    #discount
    print()
    print('Average discount of', df.groupby('Sub-Category')['Discount'].mean().sort_values(ascending=False) * 100)

    print()
    avg_profit_discount = df.groupby('Discount')['Profit'].mean()
    print('Average profit of Discount', avg_profit_discount)