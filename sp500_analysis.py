#!/usr/bin/env python3
"""
S&P 500 Market Concentration Analysis

Analyzes the divergence between the top 7 performing stocks in the S&P 500
vs the rest of the index, demonstrating the "narrow market" phenomenon
observed in 2023/24.
"""

import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Configuration
START_DATE = "2020-01-01"
END_DATE = "2025-01-01"
OUTPUT_DIR = "."

def get_sp500_tickers():
    """Get S&P 500 constituent tickers."""
    print("Loading S&P 500 constituents...")
    # Current S&P 500 constituents (as of late 2024)
    # Using hardcoded list due to Wikipedia access restrictions
    sp500_tickers = [
        "AAPL", "ABBV", "ABT", "ACN", "ADBE", "ADI", "ADM", "ADP", "ADSK", "AEE",
        "AEP", "AES", "AFL", "AIG", "AIZ", "AJG", "AKAM", "ALB", "ALGN", "ALL",
        "ALLE", "AMAT", "AMCR", "AMD", "AME", "AMGN", "AMP", "AMT", "AMZN", "ANET",
        "ANSS", "AON", "AOS", "APA", "APD", "APH", "APTV", "ARE", "ATO", "AVB",
        "AVGO", "AVY", "AWK", "AXON", "AXP", "AZO", "BA", "BAC", "BALL", "BAX",
        "BBWI", "BBY", "BDX", "BEN", "BF-B", "BG", "BIIB", "BIO", "BK", "BKNG",
        "BKR", "BLDR", "BLK", "BMY", "BR", "BRK-B", "BRO", "BSX", "BWA", "BX",
        "BXP", "C", "CAG", "CAH", "CARR", "CAT", "CB", "CBOE", "CBRE", "CCI",
        "CCL", "CDNS", "CDW", "CE", "CEG", "CF", "CFG", "CHD", "CHRW", "CHTR",
        "CI", "CINF", "CL", "CLX", "CMCSA", "CME", "CMG", "CMI", "CMS", "CNC",
        "CNP", "COF", "COO", "COP", "COR", "COST", "CPAY", "CPB", "CPRT", "CPT",
        "CRL", "CRM", "CRWD", "CSCO", "CSGP", "CSX", "CTAS", "CTLT", "CTRA", "CTSH",
        "CTVA", "CVS", "CVX", "CZR", "D", "DAL", "DAY", "DD", "DE", "DECK",
        "DFS", "DG", "DGX", "DHI", "DHR", "DIS", "DLR", "DLTR", "DOC", "DOV",
        "DOW", "DPZ", "DRI", "DTE", "DUK", "DVA", "DVN", "DXCM", "EA", "EBAY",
        "ECL", "ED", "EFX", "EG", "EIX", "EL", "ELV", "EMN", "EMR", "ENPH",
        "EOG", "EPAM", "EQIX", "EQR", "EQT", "ES", "ESS", "ETN", "ETR", "ETSY",
        "EVRG", "EW", "EXC", "EXPD", "EXPE", "EXR", "F", "FANG", "FAST", "FCX",
        "FDS", "FDX", "FE", "FFIV", "FI", "FICO", "FIS", "FITB", "FMC", "FOX",
        "FOXA", "FRT", "FSLR", "FTNT", "FTV", "GD", "GDDY", "GE", "GEHC", "GEN",
        "GEV", "GILD", "GIS", "GL", "GLW", "GM", "GNRC", "GOOG", "GOOGL", "GPC",
        "GPN", "GRMN", "GS", "GWW", "HAL", "HAS", "HBAN", "HCA", "HD", "HES",
        "HIG", "HII", "HLT", "HOLX", "HON", "HPE", "HPQ", "HRL", "HSIC", "HST",
        "HSY", "HUBB", "HUM", "HWM", "IBM", "ICE", "IDXX", "IEX", "IFF", "ILMN",
        "INCY", "INTC", "INTU", "INVH", "IP", "IPG", "IQV", "IR", "IRM", "ISRG",
        "IT", "ITW", "IVZ", "J", "JBHT", "JBL", "JCI", "JKHY", "JNJ", "JNPR",
        "JPM", "K", "KDP", "KEY", "KEYS", "KHC", "KIM", "KLAC", "KMB", "KMI",
        "KMX", "KO", "KR", "KVUE", "L", "LDOS", "LEN", "LH", "LHX", "LIN",
        "LKQ", "LLY", "LMT", "LNT", "LOW", "LRCX", "LULU", "LUV", "LVS", "LW",
        "LYB", "LYV", "MA", "MAA", "MAR", "MAS", "MCD", "MCHP", "MCK", "MCO",
        "MDLZ", "MDT", "MET", "META", "MGM", "MHK", "MKC", "MKTX", "MLM", "MMC",
        "MMM", "MNST", "MO", "MOH", "MOS", "MPC", "MPWR", "MRK", "MRNA", "MRO",
        "MS", "MSCI", "MSFT", "MSI", "MTB", "MTCH", "MTD", "MU", "NCLH", "NDAQ",
        "NDSN", "NEE", "NEM", "NFLX", "NI", "NKE", "NOC", "NOW", "NRG", "NSC",
        "NTAP", "NTRS", "NUE", "NVDA", "NVR", "NWS", "NWSA", "NXPI", "O", "ODFL",
        "OKE", "OMC", "ON", "ORCL", "ORLY", "OTIS", "OXY", "PANW", "PARA", "PAYC",
        "PAYX", "PCAR", "PCG", "PEG", "PEP", "PFE", "PFG", "PG", "PGR", "PH",
        "PHM", "PKG", "PLD", "PLTR", "PM", "PNC", "PNR", "PNW", "PODD", "POOL",
        "PPG", "PPL", "PRU", "PSA", "PSX", "PTC", "PWR", "PYPL", "QCOM", "QRVO",
        "RCL", "REG", "REGN", "RF", "RJF", "RL", "RMD", "ROK", "ROL", "ROP",
        "ROST", "RSG", "RTX", "RVTY", "SBAC", "SBUX", "SCHW", "SHW", "SJM", "SLB",
        "SMCI", "SNA", "SNPS", "SO", "SOLV", "SPG", "SPGI", "SRE", "STE", "STLD",
        "STT", "STX", "STZ", "SW", "SWK", "SWKS", "SYF", "SYK", "SYY", "T",
        "TAP", "TDG", "TDY", "TECH", "TEL", "TER", "TFC", "TFX", "TGT", "TJX",
        "TMO", "TMUS", "TPR", "TRGP", "TRMB", "TROW", "TRV", "TSCO", "TSLA", "TSN",
        "TT", "TTWO", "TXN", "TXT", "TYL", "UAL", "UBER", "UDR", "UHS", "ULTA",
        "UNH", "UNP", "UPS", "URI", "USB", "V", "VICI", "VLO", "VLTO", "VMC",
        "VRSK", "VRSN", "VRTX", "VST", "VTR", "VTRS", "VZ", "WAB", "WAT", "WBA",
        "WBD", "WDC", "WEC", "WELL", "WFC", "WM", "WMB", "WMT", "WRB", "WST",
        "WTW", "WY", "WYNN", "XEL", "XOM", "XYL", "YUM", "ZBH", "ZBRA", "ZTS"
    ]
    return sp500_tickers

def download_stock_data(tickers, start, end):
    """Download historical data for given tickers."""
    print(f"Downloading data for {len(tickers)} stocks...")
    data = yf.download(tickers, start=start, end=end, progress=True, threads=True)
    return data['Close'] if 'Close' in data else data['Adj Close']

def calculate_returns(prices):
    """Calculate total return for each stock."""
    # Get first and last valid prices for each stock
    first_prices = prices.apply(lambda x: x.dropna().iloc[0] if len(x.dropna()) > 0 else np.nan)
    last_prices = prices.apply(lambda x: x.dropna().iloc[-1] if len(x.dropna()) > 0 else np.nan)

    total_returns = (last_prices - first_prices) / first_prices * 100
    return total_returns.dropna().sort_values(ascending=False)

def create_portfolio_index(prices, tickers, name="Portfolio"):
    """Create an equal-weighted index from given tickers."""
    portfolio_prices = prices[tickers].copy()
    # Normalize to start at 100
    normalized = portfolio_prices.div(portfolio_prices.iloc[0]) * 100
    # Equal weighted average
    portfolio_index = normalized.mean(axis=1)
    portfolio_index.name = name
    return portfolio_index

def main():
    print("=" * 60)
    print("S&P 500 Market Concentration Analysis")
    print("=" * 60)
    print(f"Analysis Period: {START_DATE} to {END_DATE}")
    print()

    # Step 1: Get S&P 500 constituents
    sp500_tickers = get_sp500_tickers()
    print(f"Found {len(sp500_tickers)} S&P 500 constituents")

    # Step 2: Download S&P 500 index data
    print("\nDownloading S&P 500 index (^GSPC)...")
    sp500_index = yf.download("^GSPC", start=START_DATE, end=END_DATE, progress=False)['Close']
    sp500_index.to_csv(f"{OUTPUT_DIR}/SP500_index.csv")
    print("Saved: SP500_index.csv")

    # Step 3: Download all constituent stock data
    prices = download_stock_data(sp500_tickers, START_DATE, END_DATE)

    # Step 4: Calculate returns and find top 7 performers
    print("\nCalculating returns...")
    returns = calculate_returns(prices)

    top_7 = returns.head(7)
    print("\n" + "=" * 60)
    print("TOP 7 PERFORMING S&P 500 STOCKS")
    print("=" * 60)
    for i, (ticker, ret) in enumerate(top_7.items(), 1):
        print(f"{i}. {ticker}: +{ret:.1f}%")

    top_7_tickers = top_7.index.tolist()

    # Step 5: Create the two portfolios
    remaining_tickers = [t for t in prices.columns if t not in top_7_tickers and not prices[t].isna().all()]

    print(f"\nCreating portfolios:")
    print(f"  - Top 7 portfolio: {len(top_7_tickers)} stocks")
    print(f"  - Rest of S&P 500: {len(remaining_tickers)} stocks")

    # Create normalized indices
    top_7_index = create_portfolio_index(prices, top_7_tickers, "Top 7 Performers")
    rest_index = create_portfolio_index(prices, remaining_tickers, "Rest of S&P 500")
    sp500_normalized = sp500_index / sp500_index.iloc[0] * 100
    sp500_normalized.name = "S&P 500 Index"

    # Combine into a dataframe
    # Ensure all series are 1-dimensional
    sp500_norm_series = sp500_normalized.squeeze() if hasattr(sp500_normalized, 'squeeze') else sp500_normalized

    comparison_df = pd.DataFrame({
        'Top_7_Performers': top_7_index,
        'Rest_of_SP500': rest_index,
        'SP500_Index': sp500_norm_series
    })
    comparison_df.to_csv(f"{OUTPUT_DIR}/portfolio_comparison.csv")
    print("\nSaved: portfolio_comparison.csv")

    # Step 6: Calculate spread/divergence
    spread = top_7_index - rest_index
    spread.name = "Spread"
    spread_df = pd.DataFrame({'Spread': spread})
    spread_df.to_csv(f"{OUTPUT_DIR}/spread_analysis.csv")
    print("Saved: spread_analysis.csv")

    # Calculate statistics
    print("\n" + "=" * 60)
    print("PERFORMANCE SUMMARY")
    print("=" * 60)

    final_top7 = float(top_7_index.iloc[-1])
    final_rest = float(rest_index.iloc[-1])
    final_sp500 = float(sp500_norm_series.iloc[-1])

    print(f"Top 7 Performers:  {final_top7:.1f} (Return: +{final_top7 - 100:.1f}%)")
    print(f"Rest of S&P 500:   {final_rest:.1f} (Return: +{final_rest - 100:.1f}%)")
    print(f"S&P 500 Index:     {final_sp500:.1f} (Return: +{final_sp500 - 100:.1f}%)")
    print(f"\nSpread (Top 7 - Rest): {final_top7 - final_rest:.1f} percentage points")

    # Step 7: Create visualizations
    print("\n" + "=" * 60)
    print("GENERATING CHARTS")
    print("=" * 60)

    # Set style
    plt.style.use('seaborn-v0_8-whitegrid')

    # Figure 1: Performance Comparison
    fig1, ax1 = plt.subplots(figsize=(14, 8))
    ax1.plot(comparison_df.index, comparison_df['Top_7_Performers'],
             label='Top 7 Performers', linewidth=2.5, color='#2E86AB')
    ax1.plot(comparison_df.index, comparison_df['Rest_of_SP500'],
             label='Rest of S&P 500', linewidth=2.5, color='#A23B72')
    ax1.plot(comparison_df.index, comparison_df['SP500_Index'],
             label='S&P 500 Index', linewidth=2, linestyle='--', color='#F18F01')

    ax1.set_title('S&P 500 Market Concentration: Top 7 Performers vs Rest\n(Normalized to 100 at start)',
                  fontsize=14, fontweight='bold')
    ax1.set_xlabel('Date', fontsize=12)
    ax1.set_ylabel('Index Value (Base = 100)', fontsize=12)
    ax1.legend(loc='upper left', fontsize=11)
    ax1.axhline(y=100, color='gray', linestyle=':', alpha=0.5)

    # Add annotations for final values
    ax1.annotate(f'{final_top7:.0f}', xy=(comparison_df.index[-1], final_top7),
                 xytext=(10, 0), textcoords='offset points', fontsize=10, fontweight='bold', color='#2E86AB')
    ax1.annotate(f'{final_rest:.0f}', xy=(comparison_df.index[-1], final_rest),
                 xytext=(10, 0), textcoords='offset points', fontsize=10, fontweight='bold', color='#A23B72')
    ax1.annotate(f'{final_sp500:.0f}', xy=(comparison_df.index[-1], final_sp500),
                 xytext=(10, 0), textcoords='offset points', fontsize=10, fontweight='bold', color='#F18F01')

    plt.tight_layout()
    fig1.savefig(f'{OUTPUT_DIR}/figure1_performance_comparison.png', dpi=150, bbox_inches='tight')
    print("Saved: figure1_performance_comparison.png")
    plt.close(fig1)

    # Figure 2: Spread/Divergence Over Time
    fig2, (ax2a, ax2b) = plt.subplots(2, 1, figsize=(14, 10), gridspec_kw={'height_ratios': [2, 1]})

    # Top panel: Both indices
    ax2a.fill_between(comparison_df.index, comparison_df['Top_7_Performers'],
                      comparison_df['Rest_of_SP500'], alpha=0.3, color='#2E86AB', label='Spread Area')
    ax2a.plot(comparison_df.index, comparison_df['Top_7_Performers'],
              label='Top 7 Performers', linewidth=2, color='#2E86AB')
    ax2a.plot(comparison_df.index, comparison_df['Rest_of_SP500'],
              label='Rest of S&P 500', linewidth=2, color='#A23B72')
    ax2a.set_title('Market Divergence: The Growing Gap Between Top Performers and the Rest',
                   fontsize=14, fontweight='bold')
    ax2a.set_ylabel('Index Value (Base = 100)', fontsize=12)
    ax2a.legend(loc='upper left', fontsize=11)
    ax2a.axhline(y=100, color='gray', linestyle=':', alpha=0.5)

    # Bottom panel: Spread
    ax2b.fill_between(spread.index, 0, spread.values,
                      where=(spread.values >= 0), alpha=0.5, color='green', label='Positive Spread')
    ax2b.fill_between(spread.index, 0, spread.values,
                      where=(spread.values < 0), alpha=0.5, color='red', label='Negative Spread')
    ax2b.plot(spread.index, spread.values, color='black', linewidth=1.5)
    ax2b.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
    ax2b.set_title('Spread: Top 7 vs Rest (Percentage Points)', fontsize=12, fontweight='bold')
    ax2b.set_xlabel('Date', fontsize=12)
    ax2b.set_ylabel('Spread (pts)', fontsize=12)

    plt.tight_layout()
    fig2.savefig(f'{OUTPUT_DIR}/figure2_spread_divergence.png', dpi=150, bbox_inches='tight')
    print("Saved: figure2_spread_divergence.png")
    plt.close(fig2)

    # Figure 3: Annual Returns Comparison (Bar Chart)
    # Calculate yearly returns
    yearly_data = comparison_df.resample('Y').last()
    yearly_returns = yearly_data.pct_change() * 100
    yearly_returns = yearly_returns.dropna()

    fig3, ax3 = plt.subplots(figsize=(12, 7))

    years = yearly_returns.index.year.tolist()
    x = np.arange(len(years))
    width = 0.25

    bars1 = ax3.bar(x - width, yearly_returns['Top_7_Performers'], width,
                    label='Top 7 Performers', color='#2E86AB')
    bars2 = ax3.bar(x, yearly_returns['Rest_of_SP500'], width,
                    label='Rest of S&P 500', color='#A23B72')
    bars3 = ax3.bar(x + width, yearly_returns['SP500_Index'], width,
                    label='S&P 500 Index', color='#F18F01')

    ax3.set_title('Annual Returns: Top 7 vs Rest of S&P 500', fontsize=14, fontweight='bold')
    ax3.set_xlabel('Year', fontsize=12)
    ax3.set_ylabel('Annual Return (%)', fontsize=12)
    ax3.set_xticks(x)
    ax3.set_xticklabels(years)
    ax3.legend(fontsize=11)
    ax3.axhline(y=0, color='black', linestyle='-', linewidth=0.5)

    # Add value labels on bars
    for bars in [bars1, bars2, bars3]:
        for bar in bars:
            height = bar.get_height()
            ax3.annotate(f'{height:.0f}%',
                        xy=(bar.get_x() + bar.get_width() / 2, height),
                        xytext=(0, 3 if height >= 0 else -10),
                        textcoords="offset points",
                        ha='center', va='bottom' if height >= 0 else 'top',
                        fontsize=8)

    plt.tight_layout()
    fig3.savefig(f'{OUTPUT_DIR}/figure3_annual_returns.png', dpi=150, bbox_inches='tight')
    print("Saved: figure3_annual_returns.png")
    plt.close(fig3)

    # Figure 4: Rolling Correlation and Volatility
    fig4, (ax4a, ax4b) = plt.subplots(2, 1, figsize=(14, 10))

    # Calculate daily returns
    daily_returns_top7 = top_7_index.pct_change()
    daily_returns_rest = rest_index.pct_change()

    # Rolling 60-day correlation
    rolling_corr = daily_returns_top7.rolling(window=60).corr(daily_returns_rest)
    ax4a.plot(rolling_corr.index, rolling_corr.values, color='#2E86AB', linewidth=1.5)
    ax4a.axhline(y=rolling_corr.mean(), color='red', linestyle='--',
                  label=f'Mean: {rolling_corr.mean():.2f}', linewidth=1.5)
    ax4a.fill_between(rolling_corr.index, rolling_corr.values, rolling_corr.mean(),
                      alpha=0.3, color='#2E86AB')
    ax4a.set_title('Rolling 60-Day Correlation: Top 7 vs Rest of S&P 500', fontsize=12, fontweight='bold')
    ax4a.set_ylabel('Correlation', fontsize=11)
    ax4a.legend(loc='lower left', fontsize=10)
    ax4a.set_ylim(0, 1)

    # Rolling volatility (annualized)
    rolling_vol_top7 = daily_returns_top7.rolling(window=60).std() * np.sqrt(252) * 100
    rolling_vol_rest = daily_returns_rest.rolling(window=60).std() * np.sqrt(252) * 100

    ax4b.plot(rolling_vol_top7.index, rolling_vol_top7.values,
              label='Top 7 Performers', color='#2E86AB', linewidth=1.5)
    ax4b.plot(rolling_vol_rest.index, rolling_vol_rest.values,
              label='Rest of S&P 500', color='#A23B72', linewidth=1.5)
    ax4b.set_title('Rolling 60-Day Annualized Volatility', fontsize=12, fontweight='bold')
    ax4b.set_xlabel('Date', fontsize=11)
    ax4b.set_ylabel('Volatility (%)', fontsize=11)
    ax4b.legend(loc='upper right', fontsize=10)

    plt.tight_layout()
    fig4.savefig(f'{OUTPUT_DIR}/figure4_correlation_volatility.png', dpi=150, bbox_inches='tight')
    print("Saved: figure4_correlation_volatility.png")
    plt.close(fig4)

    # Figure 5: Individual Top 7 Stock Performance
    fig5, ax5 = plt.subplots(figsize=(14, 8))

    top_7_prices = prices[top_7_tickers]
    top_7_normalized = top_7_prices.div(top_7_prices.iloc[0]) * 100

    colors = plt.cm.tab10(np.linspace(0, 1, 7))
    for i, ticker in enumerate(top_7_tickers):
        ax5.plot(top_7_normalized.index, top_7_normalized[ticker],
                 label=f'{ticker} (+{returns[ticker]:.0f}%)',
                 linewidth=2, color=colors[i])

    ax5.set_title('Individual Performance of Top 7 S&P 500 Stocks\n(Normalized to 100 at start)',
                  fontsize=14, fontweight='bold')
    ax5.set_xlabel('Date', fontsize=12)
    ax5.set_ylabel('Index Value (Base = 100)', fontsize=12)
    ax5.legend(loc='upper left', fontsize=10)
    ax5.axhline(y=100, color='gray', linestyle=':', alpha=0.5)

    plt.tight_layout()
    fig5.savefig(f'{OUTPUT_DIR}/figure5_top7_individual.png', dpi=150, bbox_inches='tight')
    print("Saved: figure5_top7_individual.png")
    plt.close(fig5)

    # Save top 7 tickers to file
    top7_df = pd.DataFrame({
        'Ticker': top_7_tickers,
        'Total_Return_Pct': [returns[t] for t in top_7_tickers]
    })
    top7_df.to_csv(f'{OUTPUT_DIR}/top7_performers.csv', index=False)
    print("Saved: top7_performers.csv")

    print("\n" + "=" * 60)
    print("ANALYSIS COMPLETE")
    print("=" * 60)
    print("\nKey Findings:")
    print(f"  - The top 7 performers returned +{final_top7 - 100:.1f}% over the period")
    print(f"  - The rest of the S&P 500 returned +{final_rest - 100:.1f}%")
    print(f"  - This {final_top7 - final_rest:.1f} percentage point spread illustrates")
    print(f"    the 'narrow market' phenomenon of 2023/24")
    print(f"\nTop 7 stocks: {', '.join(top_7_tickers)}")

    return comparison_df, spread, top_7_tickers

if __name__ == "__main__":
    comparison_df, spread, top_7_tickers = main()
