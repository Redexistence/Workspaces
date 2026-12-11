# $\mathrm{CO_2}$ Production & Conservation of Mass Analysis

This repository contains a Python script that calculates summary statistics, fits a linear regression trendline, and generates a publication-ready scatter plot illustrating the relationship between the volume of 5% acetic acid solution used and the average mass of carbon dioxide ($\mathrm{CO_2}$) gas produced.

## Overview

The script processes experimental trial data across three reactant volumes (`3.0 mL`, `5.0 mL`, and `9.0 mL`), computes mean $\mathrm{CO_2}$ mass yields, performs a first-degree polynomial fit (linear regression), and outputs both console summary metrics and a high-resolution plot (`co2_conservation_of_mass_plot.png`).

## Experimental Data & Results

| Acetic Acid Volume (mL) | Trial 1 (g) | Trial 2 (g) | Trial 3 (g) | Average $\mathrm{CO_2}$ Produced (g) |
| :--- | :---: | :---: | :---: | :---: |
| **3.0** | 0.11 | 0.12 | 0.11 | **0.113** |
| **5.0** | 0.18 | 0.19 | 0.19 | **0.187** |
| **9.0** | 0.33 | 0.34 | 0.33 | **0.333** |

### Computed Summary Metrics
* **Line of Best Fit:** $y = 0.0367x + 0.0033$
* **Interpolation (at 7.0 mL):** `0.260 g`
* **Extrapolation (at 11.0 mL):** `0.407 g`

## Graph Specifications

The generated figure (`co2_conservation_of_mass_plot.png`) includes:
* **Data Series:** Blue scatter points representing the average mass of $\mathrm{CO_2}$ produced per volume condition.
* **Trendline:** Red dashed line plotting the linear regression from `0.0 mL` to `10.5 mL`.
* **Axes & Grid:** X-axis bounded from `0` to `12.0 mL` (major ticks every `1.0`, minor every `0.2`) and Y-axis bounded from `0` to `0.45 g` (major ticks every `0.05`, minor every `0.01`) with major and minor gridlines enabled.
* **Resolution:** Exported at `300 DPI` with tight bounding-box cropping.

## Prerequisites & Installation

Ensure you have Python 3 installed along with `numpy` and `matplotlib`:

```bash
pip install numpy matplotlib
```

## Usage

1. Save the plotting code to a file (e.g., `plot_co2.py`).
2. Run the script from your terminal:

```bash
python plot_co2.py
```

3. View the printed summary statistics in your terminal and inspect the saved `co2_conservation_of_mass_plot.png` file in your working directory.