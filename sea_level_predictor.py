import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    fig, ax = plt.subplots(figsize=(12,6))
    ax.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], color='blue', s=10)

    # First line of best fit (all data)
    res_all = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    years_all = list(range(df['Year'].min(), 2051))
    sea_level_all = [res_all.intercept + res_all.slope * year for year in years_all]
    ax.plot(years_all, sea_level_all, color='red', label='Fit: all data')

    # Second line of best fit (since 2000)
    df_recent = df[df['Year'] >= 2000]
    res_recent = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    years_recent = list(range(2000, 2051))
    sea_level_recent = [res_recent.intercept + res_recent.slope * year for year in years_recent]
    ax.plot(years_recent, sea_level_recent, color='green', label='Fit: 2000+')

    # Labels and title
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.set_title('Rise in Sea Level')
    ax.legend()

    # Save figure
    fig.savefig('sea_level_plot.png')
    return fig
