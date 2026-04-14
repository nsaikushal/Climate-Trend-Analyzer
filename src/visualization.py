import matplotlib.pyplot as plt

def plot_trends(df):
    plt.plot(df["Date"], df["Temperature"])
    plt.title("Temperature Trend")
    plt.show()