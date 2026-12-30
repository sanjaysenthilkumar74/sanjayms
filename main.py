import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

np.random.seed(100)
data = {
    "maths": np.random.randint(50, 100, 50),
    "science": np.random.randint(50, 100, 50),
    "history": np.random.randint(50, 100, 50),
    "english": np.random.randint(50, 100, 50),
    "tamil":np.random.randint(50,100,50),
}

df = pd.DataFrame(data)
csv_path = "student_scores.csv"
df.to_csv(csv_path, index=False)

data_array = np.loadtxt(csv_path, delimiter=",", skiprows=1)
correlation_matrix = np.corrcoef(data_array, rowvar=False)

subjects = ["maths", "science", "history", "english","tamil"]

plt.figure(figsize=(8, 6))
sns.heatmap(
    correlation_matrix,
    annot=True,
    xticklabels=subjects,
    yticklabels=subjects,
    cmap="binary",
    cbar=True,
    fmt=".2f",
)
plt.title("correlation")
plt.show()
print(correlation_matrix)
plt.title("Correlation")
plt.tight_layout()
plt.savefig("correlation.png", dpi=150)
plt.show()
print(correlation_matrix)