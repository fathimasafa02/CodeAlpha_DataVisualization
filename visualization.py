import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("StudentsPerformance.csv")

# Style
sns.set_style("darkgrid")
sns.set_context("talk")

# Create dashboard
fig, axes = plt.subplots(2, 2, figsize=(16,10))

# =========================
# 1. Gender Distribution
# =========================
sns.countplot(
    x="gender",
    data=df,
    palette="Set2",
    ax=axes[0,0]
)

axes[0,0].set_title(
    "Gender Distribution",
    fontsize=16,
    fontweight="bold"
)

# =========================
# 2. Math Score Distribution
# =========================
sns.histplot(
    df["math score"],
    kde=True,
    color="purple",
    ax=axes[0,1]
)

axes[0,1].set_title(
    "Math Score Distribution",
    fontsize=16,
    fontweight="bold"
)

# =========================
# 3. Reading vs Writing
# =========================
sns.scatterplot(
    x=df["reading score"],
    y=df["writing score"],
    hue=df["gender"],
    palette="coolwarm",
    ax=axes[1,0]
)

axes[1,0].set_title(
    "Reading vs Writing Scores",
    fontsize=16,
    fontweight="bold"
)

# =========================
# 4. Correlation Heatmap
# =========================
sns.heatmap(
    df[
        ["math score",
         "reading score",
         "writing score"]
    ].corr(),

    annot=True,
    cmap="viridis",
    ax=axes[1,1]
)

axes[1,1].set_title(
    "Score Correlation Heatmap",
    fontsize=16,
    fontweight="bold"
)

# Layout
plt.tight_layout()

# Save dashboard
plt.savefig(
    "outputs/student_dashboard.png"
)

# Show dashboard
plt.show()