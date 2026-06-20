import matplotlib.pyplot as plt

def plot_series(df, columns, title="Plot"):
    plt.figure()

    for col in columns:
        plt.plot(df[col], label=col)

    plt.title(title)
    plt.legend()
    plt.show()