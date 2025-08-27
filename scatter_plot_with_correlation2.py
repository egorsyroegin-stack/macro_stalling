# -*- coding: utf-8 -*-
"""
Created on Tue Aug 13 14:07:55 2024

@author: EASyr
"""

import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd
import matplotlib.ticker as ticker
from matplotlib import font_manager as fm
from scipy.stats import linregress, pearsonr  # Added for regression and correlation

# Define font properties
font_path = 'E:\\pxp_paper\\myriad-pro\\MYRIADPRO-BOLDCOND.otf'  # Update with the path to your font file
prop = fm.FontProperties(fname=font_path, size=18)  # Set the font size for labels
title_prop = fm.FontProperties(fname=font_path, size=20)  # Set a larger font size for the title

# Load the data
df = pd.read_csv('text.csv')

# Extract the columns for the scatter plot
ery_ss = df['ery_ss']
tel_ss = df['tel_ss']

def determine_color(x, y):
    if x >= 2 and y >= 2:
        return 'red'
    elif x >= 2 and y < 2:
        return 'green'
    elif x < 2 and y >= 2:
        return 'blue'
    else:
        return 'grey'

df['color'] = df.apply(lambda row: determine_color(row['ery_ss'], row['tel_ss']), axis=1)
color_counts = df['color'].value_counts()
for color, count in color_counts.items():
    print(f'{color.capitalize()}: {count}')

# Create a scatter plot with Seaborn
plt.figure(figsize=(10, 8))
sns.set(style='whitegrid')

# Plot with customizations
scatter = sns.scatterplot(data=df,
    hue='color',
    x=ery_ss, y=tel_ss,
    alpha=1,  # Transparency
    palette={'red': 'red', 'green': 'green', 'blue': 'blue', 'grey': 'grey'},
    edgecolor='black',  # Edge color
    linewidth=0.5,  # Edge line width
    s=20,
    legend=False
)

# Set x and y scales to logarithmic base 2
plt.xscale('log', base=2)
plt.yscale('log', base=2)

# Define a function to format ticks as log2 of the actual values
def log_formatter(val, pos):
    return f'{np.log2(val):.0f}'

# Ticks customization
log_ticks = []
base = 2
for i in range(-8, 12):
    v = base**i
    log_ticks.append(v)

x_ticks = log_ticks
y_ticks = log_ticks

# Set custom tick positions and labels
plt.xticks(ticks=x_ticks, labels=[log_formatter(val, None) for val in x_ticks], fontsize=14, fontproperties=prop, fontweight='bold')
plt.yticks(ticks=y_ticks, labels=[log_formatter(val, None) for val in y_ticks], fontsize=14, fontproperties=prop, fontweight='bold')
plt.axvline(x=2, color='blue', linestyle='--', linewidth=1.5)  # Removed label
plt.axhline(y=2, color='blue', linestyle='--', linewidth=1.5)  # Removed label

# Calculate correlation coefficient and regression line on log2-transformed data
log_ery_ss = np.log2(ery_ss)
log_tel_ss = np.log2(tel_ss)

# Remove any infinite or NaN values (which can occur if ery_ss or tel_ss <= 0)
valid_mask = np.isfinite(log_ery_ss) & np.isfinite(log_tel_ss)
log_ery_ss = log_ery_ss[valid_mask]
log_tel_ss = log_tel_ss[valid_mask]

# Calculate Pearson correlation coefficient
corr, _ = pearsonr(log_ery_ss, log_tel_ss)
print(f"Pearson correlation coefficient (log2-transformed): {corr:.3f}")

# Perform linear regression on log2-transformed data
slope, intercept, r_value, p_value, std_err = linregress(log_ery_ss, log_tel_ss)

# Generate points for the regression line
x_fit = np.array([min(log_ery_ss), max(log_ery_ss)])
y_fit = slope * x_fit + intercept

# Convert back to original scale for plotting
x_fit_orig = 2 ** x_fit
y_fit_orig = 2 ** y_fit

# Plot the regression line without label
plt.plot(x_fit_orig, y_fit_orig, color='black', linestyle='-', linewidth=2)

# Customize axes labels and title
plt.xlabel('', fontproperties=prop, fontsize=18, fontweight='bold')
plt.ylabel('', fontproperties=prop, fontsize=18, fontweight='bold')
plt.title('', fontproperties=title_prop, fontsize=20, fontweight='bold')

# Set background color
plt.gca().set_facecolor('whitesmoke')

# Customize the plot spines
for spine in plt.gca().spines.values():
    spine.set_edgecolor('gray')
    spine.set_linewidth(1.5)

plt.tight_layout()
plt.savefig('scatter_plot_with_regression2.pdf', dpi=300, bbox_inches='tight')
# plt.show()