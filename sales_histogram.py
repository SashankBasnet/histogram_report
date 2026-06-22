import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# Dummy monthly sales data for 2025 (in $)
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
          'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

sales = [8500, 12300, 9800, 15600, 7200, 11400,
         13700, 6900, 10200, 14500, 9100, 16800]

THRESHOLD = 10000

# Color code: red if < $10K, green if >= $10K
colors = ['#E74C3C' if s < THRESHOLD else '#27AE60' for s in sales]

fig, ax = plt.subplots(figsize=(13, 7))
fig.patch.set_facecolor('#F8F9FA')
ax.set_facecolor('#F8F9FA')

bars = ax.bar(months, sales, color=colors, width=0.6, edgecolor='white', linewidth=1.2, zorder=3)

# Threshold line
ax.axhline(y=THRESHOLD, color='#2C3E50', linestyle='--', linewidth=1.8,
           label=f'Target: $10,000', zorder=4)

# Value labels on each bar
for bar, val in zip(bars, sales):
    label = f'${val/1000:.1f}K'
    va = 'bottom' if val >= THRESHOLD else 'bottom'
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 200,
            label, ha='center', va='bottom', fontsize=9.5,
            fontweight='bold', color='#2C3E50')

# Grid
ax.yaxis.grid(True, linestyle='--', alpha=0.5, color='#BDC3C7', zorder=0)
ax.set_axisbelow(True)

# Labels & formatting
ax.set_title('Monthly Sales Performance — 2025', fontsize=16, fontweight='bold',
             color='#2C3E50', pad=18)
ax.set_xlabel('Month', fontsize=12, color='#555', labelpad=10)
ax.set_ylabel('Sales Revenue (USD)', fontsize=12, color='#555', labelpad=10)

ax.set_ylim(0, max(sales) * 1.18)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'${x/1000:.0f}K'))

ax.tick_params(axis='both', labelsize=10, colors='#555')
for spine in ['top', 'right']:
    ax.spines[spine].set_visible(False)
ax.spines['left'].set_color('#BDC3C7')
ax.spines['bottom'].set_color('#BDC3C7')

# Legend
below_patch = mpatches.Patch(color='#E74C3C', label='Below Target (< $10K)')
above_patch = mpatches.Patch(color='#27AE60', label='On / Above Target (≥ $10K)')
threshold_line = plt.Line2D([0], [0], color='#2C3E50', linestyle='--', linewidth=1.8, label='Target: $10,000')
ax.legend(handles=[above_patch, below_patch, threshold_line],
          loc='upper left', fontsize=10, framealpha=0.85,
          edgecolor='#BDC3C7', facecolor='white')

# Summary annotation
total = sum(sales)
avg = total / 12
below_count = sum(1 for s in sales if s < THRESHOLD)
ax.annotate(
    f'Total: ${total/1000:.1f}K  |  Avg: ${avg/1000:.1f}K/mo  |  {below_count} months below target',
    xy=(0.5, 0.015), xycoords='figure fraction',
    ha='center', fontsize=9.5, color='#7F8C8D',
    bbox=dict(boxstyle='round,pad=0.4', facecolor='white', edgecolor='#BDC3C7', alpha=0.8)
)

plt.tight_layout(rect=[0, 0.04, 1, 1])
plt.savefig('/mnt/user-data/outputs/sales_histogram_2025.png', dpi=160, bbox_inches='tight')
print("Histogram saved.")
print(f"\nSales Summary:")
print(f"  Total 2025 Revenue : ${total:,.0f}")
print(f"  Monthly Average    : ${avg:,.0f}")
print(f"  Months Below $10K  : {below_count} ({', '.join(months[i] for i,s in enumerate(sales) if s < THRESHOLD)})")
print(f"  Best Month         : {months[sales.index(max(sales))]} (${max(sales):,})")
print(f"  Worst Month        : {months[sales.index(min(sales))]} (${min(sales):,})")
