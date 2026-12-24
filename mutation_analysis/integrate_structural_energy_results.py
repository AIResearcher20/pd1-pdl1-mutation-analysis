import pandas as pd
from pathlib import Path
from google.colab import files

folder = Path("/content/PD1_PDL1_final")

data = [
["V64H", "V", "H", -0.312, 1, 6, 65],
["L65V", "L", "V", -0.414, 0, 0, 4],
["N66V", "N", "V", -1.057, 3, 4, 121],
["Y68H", "Y", "H", -2.239, 14, 11, 225],
["M70E", "M", "E", -0.385, 0, 6, 13],
["N74G", "N", "G", -0.273, 1, 3, 55],
["K78T", "K", "T", -1.539, 8, 11, 274],
["S93A", "S", "A", 0.016, 0, 0, 1],
["L122V", "L", "V", -1.098, 0, 0, 28],
["A125V", "A", "V", 0.061, 0, 0, 25],
["A132I", "A", "I", 0.060, 14, 12, 197]
]

df = pd.DataFrame(
data,
columns=[
"Mutation",
"4ZQK_residue",
"5IUS_residue",
"Predicted_Delta_Delta_G",
"4ZQK_contacts_below_4A",
"5IUS_contacts_AC",
"4ZQK_contacts_below_8A"
]
)

df.to_csv(
folder / "integrated_structural_energy_analysis.csv",
index=False
)

display(df)

print("Integrated table saved.")

files.download(
str(folder / "integrated_structural_energy_analysis.csv")
)
