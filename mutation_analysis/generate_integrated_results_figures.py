import os
import zipfile
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from google.colab import files

OUT = "/content/PD1_PDL1_Figures"
os.makedirs(OUT, exist_ok=True)

-----------------------------

Data: 10 PD-1 substitutions

-----------------------------

mutations = [
"V64H", "N66V", "Y68H", "M70E", "N74G",
"K78T", "S93A", "L122V", "A125V", "A132I"
]

ddg = [
-0.312, -1.057, -2.239, -0.385, -0.273,
-1.539, 0.016, -1.098, 0.061, 0.060
]

contacts_4zqk = [1, 3, 14, 0, 1, 8, 0, 0, 0, 14]
contacts_5ius_AC = [6, 3, 11, 7, 4, 11, 0, 0, 0, 13]
contacts_5ius_BD = [5, 4, 15, 5, 1, 10, 0, 0, 0, 10]

displacement = [
0.242, 0.361, 0.661, 0.691, 3.098,
0.951, 0.885, 0.731, 0.215, 1.608
]

plt.rcParams.update({
"font.size": 11,
"axes.titlesize": 14,
"axes.labelsize": 12,
"figure.dpi": 120
})

=====================================

FIGURE 1: Individual mutation effects

=====================================

fig, ax = plt.subplots(figsize=(10, 6))

order = np.argsort(ddg)
sorted_mutations = np.array(mutations)[order]
sorted_ddg = np.array(ddg)[order]

ax.barh(sorted_mutations, sorted_ddg)
ax.axvline(0, linewidth=1)
ax.set_xlabel("Predicted ΔΔG (kcal/mol)")
ax.set_ylabel("PD-1 substitution")
ax.set_title("Individual Mutation Predictions: PD-1/PD-L1")
ax.grid(axis="x", alpha=0.25)

plt.tight_layout()
plt.savefig(f"{OUT}/Figure_1_Mutation_Effects.png",
dpi=300, bbox_inches="tight")
plt.show()

=====================================

FIGURE 2: Structural contact comparison

=====================================

x = np.arange(len(mutations))
width = 0.25

fig, ax = plt.subplots(figsize=(13, 6))

ax.bar(x - width, contacts_4zqk, width, label="4ZQK B-A")
ax.bar(x, contacts_5ius_AC, width, label="5IUS A-C")
ax.bar(x + width, contacts_5ius_BD, width, label="5IUS B-D")

ax.set_xticks(x)
ax.set_xticklabels(mutations, rotation=45, ha="right")
ax.set_ylabel("Atom-pair contacts below 4 Å")
ax.set_xlabel("PD-1 substitution")
ax.set_title("Structural Interface Contact Comparison")
ax.legend()
ax.grid(axis="y", alpha=0.25)

plt.tight_layout()
plt.savefig(f"{OUT}/Figure_2_Interface_Contacts.png",
dpi=300, bbox_inches="tight")
plt.show()

=====================================

FIGURE 3: Local structural displacement

=====================================

fig, ax = plt.subplots(figsize=(10, 6))

ax.bar(mutations, displacement)

ax.set_ylabel("Cα displacement (Å)")
ax.set_xlabel("PD-1 position")
ax.set_title("Local Structural Displacement After Superposition")
ax.tick_params(axis="x", rotation=45)
ax.grid(axis="y", alpha=0.25)

plt.tight_layout()
plt.savefig(f"{OUT}/Figure_3_Local_Displacement.png",
dpi=300, bbox_inches="tight")
plt.show()

=====================================

Export numerical data

=====================================

df = pd.DataFrame({
"Mutation": mutations,
"Predicted_Delta_Delta_G": ddg,
"4ZQK_Contacts_below_4A": contacts_4zqk,
"5IUS_AC_Contacts_below_4A": contacts_5ius_AC,
"5IUS_BD_Contacts_below_4A": contacts_5ius_BD,
"Local_CA_Displacement_A": displacement
})

csv_path = f"{OUT}/Integrated_Results.csv"
df.to_csv(csv_path, index=False)

=====================================

ZIP all outputs

=====================================

zip_path = "/content/PD1_PDL1_Figures.zip"

with zipfile.ZipFile(zip_path, "w") as z:
for filename in os.listdir(OUT):
z.write(
os.path.join(OUT, filename),
arcname=filename
)

print("All figures and data have been saved.")
files.download(zip_path)
