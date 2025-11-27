import matplotlib.pyplot as plt

def save_price_chart(df, path="reports/price_chart.png"):
    plt.figure()
    df["4. close"].plot()
    plt.title("Stock Close Price")
    plt.savefig(path)
    plt.close()
