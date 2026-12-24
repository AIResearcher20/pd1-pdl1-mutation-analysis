import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

folder = Path("/content/PD1_PDL1_final")

df = pd.read_csv(
folder / "individual_mutation_predictions.csv"
)

df = df.sort_values("Predicted_Delta_Delta_G")

plt.figure(figsize=(10, 6))

plt.barh(
df["Mutation"],
df["Predicted_Delta_Delta_G"]
)

plt.axvline(0, linewidth=1)
plt.xlabel("Predicted ΔΔG (kcal/mol)")
plt.ylabel("PD-1 substitution")
plt.title("Individual mutation effects on PD-1/PD-L1 binding")

plt.tight_layout()

plt.savefig(
folder / "05_individual_mutation_effects.png",
dpi=300,
bbox_inches="tight"
)

plt.show()

print("Figure saved successfully.")
