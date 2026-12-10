import matplotlib.pyplot as plt

# تنظیم فونت استاندارد انگلیسی برای مقالات
plt.rcParams['font.family'] = 'Arial'

# ==========================================
# شکل ۳: مقایسه دقت پیشبینی (نمودار میلهای)
# ==========================================
labels = ['Co-occurrence', 'General Frequency']
accuracy = [7.19, 6.93]
colors = ["#588DDE", '#F44336'] # رنگهای آکادمیک (آبی نفتی و قرمز آجری)

fig, ax = plt.subplots(figsize=(8, 6))
bars = ax.bar(labels, accuracy, color=colors, width=0.5, edgecolor='black', linewidth=0.5)

ax.set_title('Comparison of Hidden Item Prediction Accuracy (Rank-1)', fontsize=14, fontweight='bold', pad=15)
ax.set_ylabel('Accuracy (%)', fontsize=12)
ax.set_ylim(0, 9)
ax.yaxis.grid(True, linestyle='--', alpha=0.7)
ax.set_axisbelow(True)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

for bar in bars:
    yval = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2, yval + 0.1, f'{yval}%', ha='center', va='bottom', fontsize=12, fontweight='bold')

plt.savefig('Figure_3_Accuracy.png', dpi=300, bbox_inches='tight')
plt.close()
print("Figure 3 saved.")

# ==========================================
# شکل ۴: وضعیت تسویه مالی (نمودار دایرهای / دونات)
# ==========================================
import matplotlib.pyplot as plt

# ==========================================
# Figure 4: Financial Allocation Status (Donut Chart)
# ==========================================
labels_sim = ['Full Settlement', 'Unsettled (Deficit)']
sizes = [2338, 7497]
colors_donut = ['#4CAF50', '#F44336']

total_scenarios = 9835
modified_carts = 4450
modified_pct = modified_carts / total_scenarios * 100

fig, ax = plt.subplots(figsize=(9, 6))

# Keep the green segment on the left and the red segment on the right.
# The green segment is centered at 180 degrees.
green_angle = sizes[0] / sum(sizes) * 360
start_angle = 180 + green_angle / 2

wedges, texts = ax.pie(
    sizes,
    labels=None,
    colors=colors_donut,
    startangle=start_angle,
    counterclock=False,
    wedgeprops=dict(width=0.4, edgecolor='white', linewidth=2)
)

# Percentages: same horizontal level, centered on the donut bands.
ax.text(-0.8, 0, '23.8%', ha='center', va='center',
        fontsize=12, fontweight='bold', color='white')
ax.text(0.8, 0, '76.2%', ha='center', va='center',
        fontsize=12, fontweight='bold', color='white')

# Labels: same horizontal level, outside the donut.
ax.text(-1.12, 0, labels_sim[0], ha='right', va='center', fontsize=11)
ax.text(1.12, 0, labels_sim[1], ha='left', va='center', fontsize=11)

# Overlapping metric displayed separately in the center.
ax.text(0, 0, f'Modified Carts\n{modified_pct:.1f}%',
        ha='center', va='center', fontsize=12, fontweight='bold')

ax.set_title('Percentage Distribution of Financial Allocation Status',
             fontsize=14, fontweight='bold', pad=15)
ax.set_aspect('equal')
ax.set_xlim(-1.9, 1.9)
ax.set_ylim(-1.25, 1.25)
plt.tight_layout()
plt.savefig('Figure_4_Status_Donut.png', dpi=300, bbox_inches='tight')
plt.close()
print('Figure 4 saved.')



