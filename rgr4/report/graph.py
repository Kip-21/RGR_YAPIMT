from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

OUTPUT = Path(__file__).with_name("graph.png")

plt.rcParams["font.family"] = "Times New Roman"
plt.rcParams["mathtext.fontset"] = "stix"
plt.rcParams["font.size"] = 11

x = np.linspace(1e-4, 4.0, 1200)
y = x * np.log(x)
minimum_x = np.exp(-1.0)
minimum_y = -np.exp(-1.0)

fig, ax = plt.subplots(figsize=(8.6, 4.8), dpi=220)
ax.plot(x, y, color="#205493", linewidth=2.2)
ax.scatter([minimum_x, 1.0], [minimum_y, 0.0], color="#c65d12", zorder=4, s=36)
ax.scatter([0.0], [0.0], facecolors="white", edgecolors="#205493", linewidths=1.6,
           zorder=5, s=52)
ax.annotate(r"Минимум: $(1/e,-1/e)$", xy=(minimum_x, minimum_y),
            xytext=(0.72, -0.46), arrowprops={"arrowstyle": "->", "color": "#555555"},
            ha="left", va="center")
ax.annotate(r"Нуль: $x=1$", xy=(1.0, 0.0), xytext=(1.28, 0.72),
            arrowprops={"arrowstyle": "->", "color": "#555555"}, ha="left")
ax.annotate(r"Предел $(0,0)$; $x=0$ исключён", xy=(0.0, 0.0),
            xytext=(0.48, 1.48), arrowprops={"arrowstyle": "->", "color": "#555555"},
            ha="left")

ax.axhline(0.0, color="#444444", linewidth=0.8)
ax.axvline(0.0, color="#444444", linewidth=0.8)
ax.set_xlim(-0.08, 4.1)
ax.set_ylim(-0.58, 6.05)
ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$f(x)$")
ax.grid(True, color="#d9dfe8", linewidth=0.7)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
fig.tight_layout()
fig.savefig(OUTPUT, bbox_inches="tight", facecolor="white")
