import matplotlib.pyplot as plt

def plot_discount_profit(avg_profit_discount):
    plt.figure(figsize=(10, 6))

    avg_profit_discount.plot(kind='bar')

    plt.title('Average Profit by Discount Level')
    plt.xlabel('Discount')
    plt.ylabel('Average Profit')

    plt.axhline(y=0, color='red', linestyle='--')
    plt.tight_layout()
    plt.show()