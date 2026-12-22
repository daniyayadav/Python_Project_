# Name: Daniya Yadav
# Roll Number: RU-25-10441

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

months = pd.date_range("2026-01-01", periods=12, freq="MS").strftime("%b")
revenue = np.array([120, 128, 135, 132, 145, 151, 158, 162, 170, 176, 185, 198]) * 1000
expenses = np.array([82, 86, 91, 89, 96, 101, 105, 109, 113, 118, 122, 130]) * 1000
ad_spend = np.array([8, 9, 10, 9, 11, 12, 13, 12, 14, 15, 16, 18]) * 1000
profit = revenue - expenses
category_sales = pd.Series({"Electronics": 520000, "Clothing": 390000,
                            "Home": 310000, "Books": 180000})
order_values = np.array([450, 620, 800, 1200, 950, 1500, 720, 680, 2100, 1750,
                         900, 1100, 1350, 560, 2400, 1900, 850, 1250, 1600, 700])

fig, axes = plt.subplots(2, 2, figsize=(13, 9))
fig.suptitle("Executive Business Analytics Dashboard — 2026", fontsize=16, fontweight="bold")

ax = axes[0, 0]
ax.plot(months, revenue, marker="o", label="Revenue")
ax.plot(months, expenses, marker="s", label="Expenses")
ax.set_title("Monthly Revenue vs Expenses")
ax.set_ylabel("Amount (INR)")
ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"₹{x/1000:.0f}k"))
ax.tick_params(axis="x", rotation=45)
ax.grid(True, alpha=0.3)
ax.legend()

ax = axes[0, 1]
ax.scatter(ad_spend, profit, label="Monthly profit", alpha=0.8)
ax.set_title("Advertising Spend vs Profit")
ax.set_xlabel("Advertising spend (INR)")
ax.set_ylabel("Profit (INR)")
ax.grid(True, alpha=0.3)
ax.legend()

ax = axes[1, 0]
category_sales.sort_values().plot(kind="bar", ax=ax, label="Sales")
ax.set_title("Category-wise Sales")
ax.set_xlabel("Product category")
ax.set_ylabel("Sales (INR)")
ax.tick_params(axis="x", rotation=20)
ax.grid(axis="y", alpha=0.3)
ax.legend()

ax = axes[1, 1]
ax.hist(order_values, bins=8, edgecolor="black", label="Orders")
ax.set_title("Order Value Distribution")
ax.set_xlabel("Order value (INR)")
ax.set_ylabel("Number of orders")
ax.grid(axis="y", alpha=0.3)
ax.legend()

fig.tight_layout(rect=[0, 0, 1, 0.95])
fig.savefig("dashboard.png", dpi=300, bbox_inches="tight")
plt.close(fig)
print("Dashboard saved as dashboard.png (300 DPI).")
