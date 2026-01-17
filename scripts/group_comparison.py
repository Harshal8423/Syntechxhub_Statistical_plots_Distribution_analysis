import matplotlib.pyplot as plt
import seaborn as sns


sns.set()


def compare_regions(df, output_path):
    plt.figure()
    sns.boxplot(x='Region', y='Sales', data=df)
    plt.title('Sales Comparison: Region A vs B')
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()