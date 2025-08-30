import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # 1. Importimi i të dhënave
    df = pd.read_csv("epa-sea-level.csv")

    # 2. Krijimi i scatter plot
    plt.figure(figsize=(10,6))
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], color='blue', label='Data')

    # 3. Line of best fit për të gjitha vitet
    slope, intercept, r_value, p_value, std_err = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    # Vitet për linjën e trendit deri 2050
    years_all = pd.Series(range(df['Year'].min(), 2051))
    plt.plot(years_all, intercept + slope*years_all, 'r', label='Fit: All years')

    # 4. Line of best fit që nga viti 2000
    df_recent = df[df['Year'] >= 2000]
    slope_recent, intercept_recent, r_value, p_value, std_err = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    years_recent = pd.Series(range(2000, 2051))
    plt.plot(years_recent, intercept_recent + slope_recent*years_recent, 'green', label='Fit: Since 2000')

    # 5. Shtimi i etiketimeve dhe titullit
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")
    plt.legend()

    # 6. Ruajtja e figurës
    plt.savefig('sea_level_plot.png')
    plt.show()
    
    return plt.gca()  # Për testimin nga test_module.py
