import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("features/feature_diff_summary.csv")

plt.figure(figsize=(6,4))
plt.bar(df["feature"], df["difference"])
plt.axhline(0)
plt.xticks(rotation=45, ha="right")
plt.ylabel("Difference (vibrato - no vibrato)")
plt.title("eGeMAPS feature differences")
plt.tight_layout()
plt.savefig("results/feature_difference.png", dpi=300)
plt.show()