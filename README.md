**Project Overview**

This repository analyzes S&P 500 market concentration by comparing the performance of the top 7 performing stocks versus the rest of the index. The analysis script `sp500_analysis.py` downloads data, computes indices, saves CSVs, and produces the charts listed below.

**Charts (Generated Files)**

- **Figure 1 — Performance Comparison**: `figure1_performance_comparison.png` — Normalized indices for the Top 7, the Rest of the S&P 500, and the overall S&P 500 Index.

  ![Figure 1](figure1_performance_comparison.png)

- **Figure 2 — Spread / Divergence**: `figure2_spread_divergence.png` — Two-panel figure showing the indices and the spread (Top 7 − Rest) over time.

  ![Figure 2](figure2_spread_divergence.png)

- **Figure 3 — Annual Returns Comparison**: `figure3_annual_returns.png` — Bar chart of yearly returns for Top 7, Rest, and S&P 500 Index.

  ![Figure 3](figure3_annual_returns.png)

- **Figure 4 — Rolling Correlation & Volatility**: `figure4_correlation_volatility.png` — Rolling 60-day correlation and annualized volatility comparison.

  ![Figure 4](figure4_correlation_volatility.png)

- **Figure 5 — Top 7 Individual Performance**: `figure5_top7_individual.png` — Individual normalized performance lines for each of the Top 7 stocks.

  ![Figure 5](figure5_top7_individual.png)

**Data Files**

- **`portfolio_comparison.csv`**: Time series of the three indices used for comparisons.
- **`SP500_index.csv`**: Raw S&P 500 index close prices used to build the normalized index.
- **`spread_analysis.csv`**: Time series of the spread (Top 7 − Rest).
- **`top7_performers.csv`**: The list of the Top 7 tickers and their total returns for the analysis window.

**How to reproduce the charts**

1. Create and activate a Python virtual environment (recommended):

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install required packages:

```bash
pip install pandas numpy matplotlib yfinance
```

3. Run the analysis (this will download data and generate CSVs + figures):

```bash
python3 sp500_analysis.py
```

Notes:

- The script downloads data from Yahoo Finance via `yfinance`. The download may take several minutes for all constituents and can be subject to rate limits.
- Output files are saved in the repository root (`.`) by default. If you prefer a separate `output/` folder, update `OUTPUT_DIR` in `sp500_analysis.py`.
- If you already have CSVs in the repo (e.g., `SP500_index.csv`, `portfolio_comparison.csv`) the script will overwrite them when it runs.

**Quick pointers**

- To view charts inline on GitHub, ensure the image files exist at the repository root. If you regenerate the charts locally, re-check the README in the repo to see embedded previews.
- To re-run only using existing CSVs (skip downloads), you can adapt `sp500_analysis.py` to load saved CSVs and skip the `yfinance` download steps.

If you'd like, I can:
- generate a `requirements.txt` for easy installs,
- modify the script to export outputs into an `output/` folder,
- or update the README with example excerpts of the results (numbers and top tickers) after you run the script and the images are present.
