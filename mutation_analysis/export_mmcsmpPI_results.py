import json
import pandas as pd
from pathlib import Path

result = {
"combined_prediction": -6.03,
"average_distance": 12.94,
"individual_predictions": {
"V64H": -0.312,
"N66V": -1.057,
"L65V": -0.414,
"M70E": -0.385,
"N74G": -0.273,
"S93A": 0.016,
"K78T": -1.539,
"A132I": 0.060,
"L122V": -1.098,
"Y68H": -2.239,
"A125V": 0.061
}
}

output_dir = Path("/content/PD1_PDL1_final")
output_dir.mkdir(exist_ok=True)

with open(output_dir / "mmcsm_ppi_results.json", "w") as f:
json.dump(result, f, indent=4)

df = pd.DataFrame(
list(result["individual_predictions"].items()),
columns=["Mutation", "Predicted_Delta_Delta_G"]
)

df = df.sort_values("Predicted_Delta_Delta_G")

df.to_csv(
output_dir / "individual_mutation_predictions.csv",
index=False
)

print("Combined prediction:", result["combined_prediction"])
print("\nIndividual predictions:")
display(df)

print("\nFiles saved successfully:")
print(list(output_dir.iterdir()))
