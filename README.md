# Benelli, Vehicles & Gold Price Analysis (1401–1405)

A quantitative time-series analysis comparing the monthly price growth of **Iranian motorcycles (Benelli, Galaxy, Apache)** and **domestic cars (Peugeot 206/207, Pride, Soren Plus, Quick)** against **18K Gold (1g)** and **Emami Gold Coin** over a 55-month period (**Farvardin 1401 – Aban 1405**).

This project evaluates whether vehicles retained purchasing power relative to gold during sustained inflation, measuring cumulative growth, growth multiples, Compound Monthly Growth Rate (CMGR), and real value change in gold terms.

---

## Key Findings

| Rank | Asset | Start (1401-01, M Toman) | End (1405-08, M Toman) | Total Growth | Multiple | Monthly CMGR | Value Change in Gold |
| :-: | :--- | --: | --: | --: | --: | --: | --: |
| 1 | **Emami Coin** | 12.85 | 291.50 | +2,168.48% | 22.68x | 5.84% | **+10.55%** |
| 2 | **Gold 18K (1g)** | 1.27 | 26.06 | +1,951.97% | 20.52x | 5.65% | 0.00% |
| 3 | **Galaxy NA180** | 88.00 | 785.00 | +792.05% | 8.92x | 4.06% | -56.53% |
| 4 | **Benelli 150** | 68.00 | 565.00 | +730.88% | 8.31x | 3.92% | -59.51% |
| 5 | **Benelli 180** | 92.00 | 760.00 | +726.09% | 8.26x | 3.91% | -59.74% |
| 6 | **Quick** | 205.00 | 1,620.00 | +690.24% | 7.90x | 3.83% | -61.49% |
| 7 | **Galaxy NA250** | 122.00 | 940.00 | +670.49% | 7.70x | 3.78% | -62.45% |
| 8 | **Soren Plus** | 335.00 | 2,580.00 | +670.15% | 7.70x | 3.78% | -62.47% |
| 9 | **Apache 180** | 58.00 | 440.00 | +658.62% | 7.59x | 3.75% | -63.03% |
| 10 | **Apache 150** | 42.00 | 305.00 | +626.19% | 7.26x | 3.67% | -64.61% |
| 11 | **Peugeot 207** | 385.00 | 2,720.00 | +606.49% | 7.06x | 3.62% | -65.57% |
| 12 | **Pride** | 175.00 | 1,180.00 | +574.29% | 6.74x | 3.53% | -67.14% |
| 13 | **Benelli 250** | 128.00 | 820.00 | +540.62% | 6.41x | 3.43% | -68.78% |
| 14 | **Peugeot 206** | 345.00 | 2,060.00 | +497.10% | 5.97x | 3.30% | -70.90% |

### Highlights
- **Gold outperformed every vehicle by a wide margin:** 18K Gold grew **20.52x** (+1,952%) and Emami Coin grew **22.68x** (+2,168%), while vehicles grew between **5.97x** (Peugeot 206) and **8.92x** (Galaxy NA180).
- **Purchasing power erosion in gold terms:** Measured in grams of 18K gold, **Benelli 250** lost **68.78%** of its gold-denominated value, and **Peugeot 206** lost **70.90%**.
- **Motorcycles vs. Cars:** Smaller-displacement motorcycles (Galaxy NA180, Benelli 150/180) slightly outperformed most domestic cars over the same period.

---

## Visualizations

### Benelli 250 vs. 18K Gold
![Benelli 250 vs Gold](benelli_vs_gold.png)

### Cumulative Growth vs. Gold Over Time (All 13 Assets)
![Cumulative Growth vs Gold](output/2_growth_vs_gold_over_time.png)

### Feature Growth vs. Gold Growth (Parity Scatter)
![Direct Scatter vs Gold](output/3_scatter_feature_vs_gold_growth.png)

---

## Project Structure

```text
benelli-and-gold-price-analysis/
├── analysis.py                                      # End-to-end Python script generating summary metrics & charts
├── analysis_full_machine.ipynb                      # Exploratory Jupyter Notebook
├── all_vehicles_and_gold_monthly_wide_1401_1405.csv # Combined monthly dataset (14 assets)
├── benelli_250_and_gold_monthly_1401_1405.csv       # Benelli 250 vs. Gold monthly series
├── benelli_250_historical_trend_1401_1405.csv       # Benelli 250 historical price trend
├── peugeot_206_t5_and_gold_monthly_1401_1405.csv    # Peugeot 206 Type 5 vs. Gold monthly series
├── benelli_vs_gold.png                              # Benelli 250 vs. Gold comparison chart
├── peugeot_vs_gold.png                              # Peugeot 206 vs. Gold comparison chart
├── output/
│   ├── growth_summary.csv                           # Computed growth, CMGR & gold-adjusted metrics
│   ├── 1_scatter_features_trend.png                 # Price scatter + polynomial trend per asset
│   ├── 2_growth_vs_gold_over_time.png               # Cumulative growth (%) vs. Gold 18K
│   └── 3_scatter_feature_vs_gold_growth.png         # Direct growth scatter vs. 1:1 gold parity line
├── requirements.txt
└── README.md
```

---

## Tech Stack

- **Python 3**
- **Pandas & NumPy** — Time-series calculations, CMGR, polynomial/linear trend fitting
- **Matplotlib** — Multi-panel comparative visualizations
- **Jupyter Notebook** — Interactive exploratory analysis

---

## Getting Started

1. Clone the repository:
   ```bash
   git clone https://github.com/mHR8361/benelli-and-gold-price-analysis.git
   cd benelli-and-gold-price-analysis
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the analysis script (regenerates `output/` summary and charts):
   ```bash
   python analysis.py
   ```
