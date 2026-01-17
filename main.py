from scripts.data_loader import load_data
from scripts.distribution_plots import plot_histogram, plot_kde, plot_boxplot
from scripts.group_comparison import compare_regions
from scripts.interpretation import write_interpretation


DATA_PATH = 'data/sales_distribution_data.csv'
CHART_PATH = 'outputs/charts/'




df = load_data(DATA_PATH)


plot_histogram(df, CHART_PATH + 'histogram.png')
plot_kde(df, CHART_PATH + 'kde_plot.png')
plot_boxplot(df, CHART_PATH + 'boxplot.png')
compare_regions(df, CHART_PATH + 'region_comparison.png')
write_interpretation(df, 'outputs/interpretation.txt')


print('Statistical analysis completed successfully!')