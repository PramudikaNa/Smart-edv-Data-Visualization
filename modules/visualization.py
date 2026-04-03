import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("darkgrid")

def auto_plot(df, col, types):
    fig, ax = plt.subplots()

    if col in types["numeric"]:
        sns.histplot(df[col], ax=ax)

    elif col in types["categorical"]:
        df[col].value_counts().plot(kind='bar', ax=ax)

    ax.set_title(f"Visualisasi {col}")

    return fig


def plot_correlation_heatmap(df):
    fig, ax = plt.subplots()

    corr = df.corr(numeric_only=True)
    sns.heatmap(corr, annot=True, cmap='coolwarm', ax=ax)

    return fig, corr