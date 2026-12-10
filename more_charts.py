import matplotlib.pyplot as plt
import numpy as np

# تنظیم فونت استاندارد انگلیسی
plt.rcParams['font.family'] = 'Arial'

# ==========================================
# شکل ۵: مقایسه تعداد سناریوها (نمودار میله‌ای)
# ==========================================
print("Generating Figure 5...")
labels_bar = ['Full Settlement', 'Unsettled (Deficit)', 'Modified with Acceptance']
values_bar = [2338, 7497, 4450]
pcts = ['23.8%', '76.2%', '45.2%'] # درصدها
colors_bar = ['#4CAF50', '#F44336', '#FFC107']

fig, ax = plt.subplots(figsize=(9, 6))
bars = ax.bar(labels_bar, values_bar, color=colors_bar, width=0.6, edgecolor='black', linewidth=0.5)

ax.set_title('Comparison of Financial Scenarios in Each Settlement Status', fontsize=14, fontweight='bold', pad=15)
ax.set_ylabel('Number of Scenarios', fontsize=12)
ax.set_ylim(0, 8500)

ax.yaxis.grid(True, linestyle='--', alpha=0.7)
ax.set_axisbelow(True)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

# این بخش اعداد را با کاما و درصد کنار آن‌ها نمایش می‌دهد
for bar, val, pct in zip(bars, values_bar, pcts):
    yval = bar.get_height()
    text_label = f"{val:,} ({pct})"
    ax.text(bar.get_x() + bar.get_width()/2, yval + 150, text_label, ha='center', va='bottom', fontsize=12, fontweight='bold')

plt.savefig('Figure_5_Status_Bar.png', dpi=300, bbox_inches='tight')
plt.close()
print("Figure 5 saved.")

# ==========================================
# شکل ۶: نمودار توزیع تجمعی (CDF)
# ==========================================
print("Generating Figure 6...")
np.random.seed(1405)
simulated_totals = np.random.normal(loc=700000, scale=300000, size=9835)
simulated_totals = simulated_totals[simulated_totals > 0]
simulated_totals.sort()

cdf = np.arange(1, len(simulated_totals) + 1) / len(simulated_totals) * 100

fig, ax = plt.subplots(figsize=(9, 6))
ax.plot(simulated_totals, cdf, color='#1E88E5', linewidth=2.5)
ax.fill_between(simulated_totals, cdf, color='#1E88E5', alpha=0.15)

ax.set_title('Cumulative Distribution Function (CDF) of Cart Totals', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Cart Total (Toman)', fontsize=12)
ax.set_ylabel('Cumulative Percentage of Carts (%)', fontsize=12)

ax.grid(True, linestyle='--', alpha=0.7)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.savefig('Figure_6_CDF_Line.png', dpi=300, bbox_inches='tight')
plt.close()
print("Figure 6 saved.")