# --- BONUS CHALLENGE: 2x2 Subplots on One Figure ---
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
df = pd.read_csv("Employees.csv")
fig, axs = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle(
    "Employee & Sales Data Dashboard", fontsize=16, fontweight="bold"
)
avg_salary=df.groupby("department")["salary"].mean()

# Subplot 1: Bar
bars = axs[0, 0].bar(
    avg_salary.index,
    avg_salary.values,
    color=["#4C72B0", "#55A868", "#C44E52", "#8172B2"],
)
axs[0, 0].set_title("Average Salary per Department")
axs[0, 0].set_ylabel("Salary ($)")
for bar in bars:
    yval = bar.get_height()
    axs[0, 0].text(
        bar.get_x() + bar.get_width() / 2,
        yval + 1000,
        f"${yval:,.0f}",
        ha="center",
        va="bottom",
        fontsize=9,
    )

# Subplot 2: Histogram
axs[0, 1].hist(df["salary"], bins=5, color="#55A868", edgecolor="black")
axs[0, 1].set_title("Salary Distribution")
axs[0, 1].set_xlabel("Salary ($)")
axs[0, 1].set_ylabel("Frequency")

# Subplot 3: Scatter
departments = df["department"].unique()
colors = plt.cm.Set1(np.linspace(0, 1, len(departments)))
for dept, color in zip(departments, colors):
    subset = df[df["department"] == dept]
    axs[1, 0].scatter(subset["id"], subset["salary"], label=dept, color=color)
axs[1, 0].set_title("Employee ID vs. Salary")
axs[1, 0].set_xlabel("Employee ID")
axs[1, 0].set_ylabel("Salary ($)")
axs[1, 0].legend(title="Department", fontsize=8)

# Subplot 4: Line
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]
axs[1, 1].plot(months, sales, marker="o", color="#C44E52", linewidth=2)
axs[1, 1].set_title("Monthly Sales (Jan - Jun)")
axs[1, 1].set_xlabel("Month")
axs[1, 1].set_ylabel("Sales")

plt.tight_layout(rect=(0, 0.03, 1, 0.95))
plt.savefig("bonus_combined_dashboard.png", dpi=300)
plt.close()
print("All 5 PNG charts generated successfully!")