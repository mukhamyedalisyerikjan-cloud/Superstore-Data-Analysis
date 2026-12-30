from eda import explore_dataset
from sales_analysis import analysis
from data_cleaning import clean
from visualizations import plot_discount_profit

def main():

    while True:
        print('What would you like to analyse?')
        print()
        print("1. Explore dataset")
        print("2. Sales and profit analysis")
        print("3. Product analysis")
        print("4. Customer analysis")
        print("5. Discount analysis")
        print('6. Regional analysis')
        print('7. Exit')
        
        print()
        x = input("Enter a number: ")
        match x:
            case '1':
                explore_dataset()
            case '2':
                analysis()
            case '3':
                pass
            case '4':
                pass
            case '5':
                plot_discount_profit()
            case '6':
                pass
            case '7':
                break
            case _ :
                print('Invalid input')

if __name__ == '__main__':
    main()