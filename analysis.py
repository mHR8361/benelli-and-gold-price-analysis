from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. بارگذاری دیتاست
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "all_vehicles_and_gold_monthly_wide_1401_1405.csv"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_PATH)
GOLD_COL = "gold_18k_gram_m_toman"

# عناوین انگلیسی برای جلوگیری از به‌هم‌ریختگی حروف فارسی در پیش‌فرض Matplotlib
FEATURE_LABELS = {
    "gold_18k_gram_m_toman": "Gold 18K (1g)",
    "emami_coin_m_toman": "Emami Coin",
    "benelli_250_m_toman": "Benelli 250",
    "benelli_180_m_toman": "Benelli 180",
    "benelli_150_m_toman": "Benelli 150",
    "galaxy_na180_m_toman": "Galaxy NA180",
    "galaxy_na250_m_toman": "Galaxy NA250",
    "apache_150_m_toman": "Apache 150",
    "apache_180_m_toman": "Apache 180",
    "peugeot_206_m_toman": "Peugeot 206",
    "peugeot_207_m_toman": "Peugeot 207",
    "pride_m_toman": "Pride",
    "soren_plus_m_toman": "Soren Plus",
    "quick_m_toman": "Quick",
}

FEATURE_COLS = list(FEATURE_LABELS.keys())
OTHER_COLS = [c for c in FEATURE_COLS if c != GOLD_COL]

x_idx = np.arange(len(df))
dates = df["year_month"].tolist()
tick_positions = list(range(0, len(dates), 6))
if (len(dates) - 1) - tick_positions[-1] < 3:
    tick_positions[-1] = len(dates) - 1
elif (len(dates) - 1) not in tick_positions:
    tick_positions.append(len(dates) - 1)
tick_labels = [dates[i] for i in tick_positions]

plt.style.use("seaborn-v0_8-whitegrid")

# 2. محاسبه عددی درصد رشد کل و مقایسه با طلا
gold_start, gold_end = df[GOLD_COL].iloc[0], df[GOLD_COL].iloc[-1]
gold_total_growth = ((gold_end - gold_start) / gold_start) * 100
gold_multiple = gold_end / gold_start
n_periods = len(df) - 1

summary_rows = []
for col in FEATURE_COLS:
    start_val, end_val = df[col].iloc[0], df[col].iloc[-1]
    total_growth_pct = ((end_val - start_val) / start_val) * 100
    multiple = end_val / start_val
    cmgr_pct = ((multiple ** (1 / n_periods)) - 1) * 100
    diff_vs_gold_pct = total_growth_pct - gold_total_growth
    growth_in_gold_terms_pct = ((multiple / gold_multiple) - 1) * 100

    summary_rows.append({
        "Feature": col,
        "Label": FEATURE_LABELS[col],
        f"Start ({dates[0]})": start_val,
        f"End ({dates[-1]})": end_val,
        "Total_Growth_%": round(total_growth_pct, 2),
        "Multiple_X": round(multiple, 2),
        "Monthly_CMGR_%": round(cmgr_pct, 2),
        "Diff_vs_Gold_%": round(diff_vs_gold_pct, 2),
        "Value_Change_in_Gold_%": round(growth_in_gold_terms_pct, 2),
    })

summary_df = (
    pd.DataFrame(summary_rows)
    .sort_values(by="Total_Growth_%", ascending=False)
    .reset_index(drop=True)
)
summary_df.index += 1
summary_df.to_csv(OUTPUT_DIR / "growth_summary.csv", index_label="Rank", encoding="utf-8-sig")
print(summary_df.to_string())

# 3. نمودار ۱: Scatter Plot تاریخ و قیمت هر فیچر + خط روند رشد (Trendline)
fig1, axes1 = plt.subplots(5, 3, figsize=(20, 22))
axes1 = axes1.flatten()
palette = plt.cm.tab20(np.linspace(0, 0.9, len(FEATURE_COLS)))
x_smooth = np.linspace(0, len(df) - 1, 200)

for i, col in enumerate(FEATURE_COLS):
    ax = axes1[i]
    y = df[col].values
    growth_pct = ((y[-1] - y[0]) / y[0]) * 100

    ax.scatter(x_idx, y, color=palette[i], s=32, alpha=0.85, edgecolors="black", linewidth=0.4, label="Monthly Price")
    poly_coef = np.polyfit(x_idx, y, deg=3)
    ax.plot(x_smooth, np.polyval(poly_coef, x_smooth), color="#DC2626", linewidth=2.0, linestyle="--", label="Growth Trend")

    ax.set_title(f"{FEATURE_LABELS[col]}  |  Growth: +{growth_pct:.1f}%", fontweight="bold")
    ax.set_ylabel("Million Toman")
    ax.set_xticks(tick_positions)
    ax.set_xticklabels(tick_labels, rotation=40, ha="right", fontsize=8)
    ax.legend(loc="upper left", fontsize=8)

for j in range(len(FEATURE_COLS), len(axes1)):
    axes1[j].axis("off")

fig1.suptitle(f"Scatter Plot & Price Growth Trend per Feature ({dates[0]} to {dates[-1]})", fontsize=16, fontweight="bold", y=0.995)
fig1.tight_layout(rect=[0, 0, 1, 0.985])
fig1.savefig(OUTPUT_DIR / "1_scatter_features_trend.png", dpi=200)

# 4. نمودار ۲: روند رشد تجمعی (%) هر فیچر نسبت به رشد طلا در طول زمان
cum_growth_df = pd.DataFrame({col: ((df[col] / df[col].iloc[0]) - 1) * 100 for col in FEATURE_COLS})
gold_cum = cum_growth_df[GOLD_COL].values

fig2, axes2 = plt.subplots(5, 3, figsize=(20, 22))
axes2 = axes2.flatten()

for i, col in enumerate(OTHER_COLS):
    ax = axes2[i]
    feat_cum = cum_growth_df[col].values

    ax.plot(x_idx, gold_cum, color="#D97706", linewidth=2.2, label=f"Gold 18K (+{gold_cum[-1]:.0f}%)")
    ax.fill_between(x_idx, 0, gold_cum, color="#FDE68A", alpha=0.25)
    ax.scatter(x_idx, feat_cum, color="#2563EB", s=26, alpha=0.85, label=f"{FEATURE_LABELS[col]} (+{feat_cum[-1]:.0f}%)")
    ax.plot(x_idx, feat_cum, color="#2563EB", linewidth=1.3, alpha=0.7)

    diff_pct = feat_cum[-1] - gold_cum[-1]
    ax.set_title(f"{FEATURE_LABELS[col]} vs Gold ({diff_pct:+.1f}%)", fontweight="bold")
    ax.set_ylabel("Cumulative Growth (%)")
    ax.set_xticks(tick_positions)
    ax.set_xticklabels(tick_labels, rotation=40, ha="right", fontsize=8)
    ax.legend(loc="upper left", fontsize=8)

for j in range(len(OTHER_COLS), len(axes2)):
    axes2[j].axis("off")

fig2.suptitle(f"Cumulative Growth (%) of Each Feature vs. Gold 18K Over Time", fontsize=16, fontweight="bold", y=0.995)
fig2.tight_layout(rect=[0, 0, 1, 0.985])
fig2.savefig(OUTPUT_DIR / "2_growth_vs_gold_over_time.png", dpi=200)

# 5. نمودار ۳: Scatter مستقیم درصد رشد هر فیچر در برابر درصد رشد طلا (همراه خط برابری 1:1)
fig3, axes3 = plt.subplots(5, 3, figsize=(20, 22))
axes3 = axes3.flatten()

for i, col in enumerate(OTHER_COLS):
    ax = axes3[i]
    feat_cum = cum_growth_df[col].values

    ax.scatter(gold_cum, feat_cum, c=x_idx, cmap="viridis", s=34, alpha=0.9, edgecolors="black", linewidth=0.3)
    slope, intercept = np.polyfit(gold_cum, feat_cum, deg=1)
    x_line = np.linspace(gold_cum.min(), gold_cum.max(), 100)
    ax.plot(x_line, slope * x_line + intercept, color="#DC2626", linewidth=1.8, label=f"Trend (Slope = {slope:.2f}x Gold)")

    max_lim = max(gold_cum.max(), feat_cum.max())
    ax.plot([0, max_lim], [0, max_lim], color="#6B7280", linewidth=1.2, linestyle="--", label="1:1 Parity with Gold")

    ax.set_title(f"{FEATURE_LABELS[col]} vs. Gold Growth", fontweight="bold")
    ax.set_xlabel("Gold Cumulative Growth (%)")
    ax.set_ylabel("Feature Growth (%)")
    ax.legend(loc="upper left", fontsize=8)

for j in range(len(OTHER_COLS), len(axes3)):
    axes3[j].axis("off")

fig3.suptitle("Direct Scatter: Feature Growth (%) vs. Gold Growth (%)", fontsize=16, fontweight="bold", y=0.995)
fig3.tight_layout(rect=[0, 0, 1, 0.985])
fig3.savefig(OUTPUT_DIR / "3_scatter_feature_vs_gold_growth.png", dpi=200)

plt.show()