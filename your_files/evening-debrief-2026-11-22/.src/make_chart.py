import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Palette from StylePlan: paper #2C1C11, ink #FBE9C8, primary #DE8F10, accent #3BA873
plt.rcParams["font.family"] = "DejaVu Sans"
labels = ["Direct to Embassy DC\n(tariff only)", "Viet Passport\n(Nov 2024 quote)", "VietVisas\n(bundle, all-in)", "KPN\n(under-16 bundle)"]
values = [90, 240, 250, 300]
colors = ["#3BA873", "#DE8F10", "#DE8F10", "#DE8F10"]
fig, ax = plt.subplots(figsize=(8.2, 3.6))
fig.patch.set_facecolor("#2C1C11")
ax.set_facecolor("#2C1C11")
bars = ax.barh(labels, values, color=colors, height=0.55)
ax.set_xlim(0, 340)
ax.set_xlabel("Price in US dollars", color="#FBE9C8", fontsize=10)
ax.tick_params(colors="#FBE9C8", labelsize=10)
for spine in ax.spines.values():
    spine.set_visible(False)
ax.xaxis.grid(True, color="#FBE9C8", alpha=0.18)
ax.set_axisbelow(True)
for bar, v in zip(bars, values):
    ax.text(bar.get_width()+8, bar.get_y()+bar.get_height()/2, f"${v}", va="center", color="#FBE9C8", fontsize=12, fontweight="bold")
plt.tight_layout()
plt.savefig("/home/hatch/workspace/your_files/evening-debrief-2026-11-22/.src/media/price-chart.png", dpi=200, facecolor=fig.get_facecolor())
print("chart done")
