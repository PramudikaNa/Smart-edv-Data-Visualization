import matplotlib.pyplot as plt
import seaborn as sns

def plot_histogram(df, col):
    fig, ax = plt.subplots()
    sns.histplot(df[col], ax=ax)
    sns.set_style("darkgrid")
    return fig