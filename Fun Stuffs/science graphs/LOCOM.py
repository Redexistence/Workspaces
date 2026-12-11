import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np

# 1. Input data here
volumes = [3.0, 5.0, 9.0]  # Independent variable: Volume of vinegar (mL)

# mass CO2 here
co2_trials = {
    3.0: [0.11, 0.12, 0.11],
    5.0: [0.18, 0.19, 0.19],
    9.0: [0.33, 0.34, 0.33],
}

# automatic calculations
avg_co2 = [np.mean(co2_trials[v]) for v in volumes]

# Linear (y = mx + b)
slope, intercept = np.polyfit(volumes, avg_co2, 1)

#  summary stats to copy into your Discussion & Conclusion
print("SUMMARY VALUES FOR CONCLUSION:")
for v, avg in zip(volumes, avg_co2):
  print(f"Condition {v} mL -> Average CO2: {avg:.3f} g")
sign = "+" if intercept >= 0 else "-"
print(f"Trendline Equation: y = {slope:.4f}x {sign} {abs(intercept):.4f}")
print(f"Interpolation (at 7.0 mL):  {slope * 7.0 + intercept:.3f} g")
print(f"Extrapolation (at 11.0 mL): {slope * 11.0 + intercept:.3f} g")

# 3. making the scatterplot
# lowering screen DPI (100) stops the pop-up window from zooming off-screen
fig, ax = plt.subplots(figsize=(8, 5), dpi=100)

# Scatter plot of points "--"
ax.scatter(
    volumes,
    avg_co2,
    color="#1f77b4",
    s=60,
    zorder=4,
    label="Average Mass of $\\mathrm{CO_2}$ Produced",
)

# Line of best fit
trendline_x = np.linspace(0, 10.5, 100)
trendline_y = slope * trendline_x + intercept
eq_label = (
    f"Line of Best Fit: $y = {slope:.4f}x {sign} {abs(intercept):.4f}$"
)
ax.plot(
    trendline_x,
    trendline_y,
    color="#d62728",
    linestyle="--",
    linewidth=1.8,
    zorder=3,
    label=eq_label,
)

# Two-line title so it never clips off the left/right edges
ax.set_title(
    "Effect of 5% Acetic Acid Volume on the Average Mass of\nCarbon Dioxide Gas"
    " Produced",
    fontsize=11,
    fontweight="bold",
    pad=10,
)
ax.set_xlabel(
    "Volume of 5% Acetic Acid Solution (mL)",
    fontsize=10,
    fontweight="bold",
    labelpad=6,
)
ax.set_ylabel(
    "Average Mass of Carbon Dioxide Produced (g)",
    fontsize=10,
    fontweight="bold",
    labelpad=6,
)

# Scales larger than data ranges (adjust y_max if your real data is higher)
ax.set_xlim(0, 12.0)
ax.set_ylim(0, 0.45)

# Major and minor ticks and gridlines
ax.xaxis.set_major_locator(ticker.MultipleLocator(1.0))
ax.xaxis.set_minor_locator(ticker.MultipleLocator(0.2))
ax.yaxis.set_major_locator(ticker.MultipleLocator(0.05))
ax.yaxis.set_minor_locator(ticker.MultipleLocator(0.01))

ax.grid(which="major", linestyle="-", linewidth=0.8, color="#cccccc", zorder=1)
ax.grid(which="minor", linestyle=":", linewidth=0.5, color="#e0e0e0", zorder=1)
ax.tick_params(which="both", direction="out", labelsize=9)

ax.legend(loc="upper left", frameon=True, fontsize=9)

# Ensures all labels and titles stay completely inside the window
plt.tight_layout()

# Saves a high-resolution PNG file in your folder for turning in
plt.savefig("co2_conservation_of_mass_plot.png", dpi=300, bbox_inches="tight")
plt.show()