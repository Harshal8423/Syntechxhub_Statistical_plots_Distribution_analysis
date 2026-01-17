import matplotlib.pyplot as plt
import seaborn as sns


sns.set


def plot_histogram(df, output_path):
    plt.figure()
    plt.hist(df['Sales'], bins=20)
    plt.title('Sales Distribution - Histogram')
    plt.xlabel('Sales')
    plt.ylabel('Frequency')
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()

def plot_kde(df, output_path):
    plt.figure()
    sns.kdeplot(df['Sales'], fill=True)
    plt.title('Sales Distribution - KDE')
    plt.xlabel('Sales')
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()

def plot_boxplot(df, output_path):
    plt.figure()
    sns.boxplot(x=df['Sales'])
    plt.title('Sales Distribution - Boxplot')
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()