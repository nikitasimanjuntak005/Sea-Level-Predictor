import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np

def draw_plot():
    # Import data
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])

    # Line of best fit for all data
    res = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])

    years_extended = np.arange(df['Year'].min(), 2051)
    line = res.slope * years_extended + res.intercept

    plt.plot(years_extended, line, 'r')

    # Line of best fit from 2000 onwards
    df_2000 = df[df['Year'] >= 2000]

    res2 = linregress(df_2000['Year'], df_2000['CSIRO Adjusted Sea Level'])

    years_extended2 = np.arange(2000, 2051)
    line2 = res2.slope * years_extended2 + res2.intercept

    plt.plot(years_extended2, line2, 'green')

    # Labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')

    # Save plot
    plt.savefig('sea_level_plot.png')

    return plt.gca()