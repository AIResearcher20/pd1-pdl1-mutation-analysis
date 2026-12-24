import json
import os
import zipfile
import numpy as np
import matplotlib.pyplot as plt

Load structural analysis

input_file = "/content/5IUS_structural_analysis.json"

with open(input_file, "r", encoding="utf-8") as f:
data = json.load(f)

output_dir = "/content/5IUS_figures"
os.makedirs(output_dir, exist_ok=True)

Extract data

positions = [64, 65, 66, 68, 70, 74, 78, 93, 122, 125, 132]

def extract_interface(chain):
records = {
x["position"]: x
for x in data[f"interface_chain_{chain}"]
if x.get("found")
}
return records

def extract_sasa(chain):
return {
x["position"]: x
for x in data[f"SASA_chain_{chain}"]
}

A = extract_interface("A")
B = extract_interface("B")
SA = extract_sasa("A")
SB = extract_sasa("B")

Average measurements across the two PD-1 chains

min_dist = []
contacts_4 = []
contacts_8 = []
buried_area = []

for p in positions:
min_dist.append(np.mean([
A[p]["min_distance_A"],
B[p]["min_distance_A"]
]))

contacts_4.append(np.mean([  
    A[p]["contacts_4A"],  
    B[p]["contacts_4A"]  
]))  

contacts_8.append(np.mean([  
    A[p]["contacts_8A"],  
    B[p]["contacts_8A"]  
]))  

buried_area.append(np.mean([  
    SA[p]["buried_area"],  
    SB[p]["buried_area"]  
]))

Figure 1: Contact map

fig, ax = plt.subplots(figsize=(11, 5))

x = np.arange(len(positions))
width = 0.36

ax.bar(x - width/2, contacts_4, width, label="Contacts < 4 Å")
ax.bar(x + width/2, contacts_8, width, label="Contacts < 8 Å")

ax.set_xticks(x)
ax.set_xticklabels(positions)
ax.set_xlabel("PD-1 residue position")
ax.set_ylabel("Number of atom-pair contacts")
ax.set_title("PD-1 / PD-L1 Interface Contacts")
ax.legend()
ax.grid(axis="y", alpha=0.25)

plt.tight_layout()
plt.savefig(f"{output_dir}/01_contact_map.png", dpi=300)
plt.show()
plt.close()

Figure 2: Minimum distance

fig, ax = plt.subplots(figsize=(11, 5))

ax.bar(positions, min_dist)

ax.axhline(4, linestyle="--", label="4 Å reference")
ax.set_xlabel("PD-1 residue position")
ax.set_ylabel("Minimum distance (Å)")
ax.set_title("Minimum Distance to Interaction Partner")
ax.legend()
ax.grid(axis="y", alpha=0.25)

plt.tight_layout()
plt.savefig(f"{output_dir}/02_minimum_distance.png", dpi=300)
plt.show()
plt.close()

Figure 3: Buried surface area

fig, ax = plt.subplots(figsize=(11, 5))

ax.bar(positions, buried_area)

ax.set_xlabel("PD-1 residue position")
ax.set_ylabel("Buried surface area (Å²)")
ax.set_title("Residue-Level Buried Surface Area")
ax.grid(axis="y", alpha=0.25)

plt.tight_layout()
plt.savefig(f"{output_dir}/03_buried_surface_area.png", dpi=300)
plt.show()
plt.close()

Figure 4: Combined structural summary

fig, axes = plt.subplots(3, 1, figsize=(12, 10), sharex=True)

axes[0].plot(positions, min_dist, marker="o")
axes[0].set_ylabel("Distance (Å)")
axes[0].set_title("Structural Summary of PD-1 Residue Differences")
axes[0].grid(alpha=0.25)

axes[1].bar(positions, contacts_4)
axes[1].set_ylabel("Contacts < 4 Å")
axes[1].grid(axis="y", alpha=0.25)

axes[2].bar(positions, buried_area)
axes[2].set_ylabel("Buried area (Å²)")
axes[2].set_xlabel("PD-1 residue position")
axes[2].grid(axis="y", alpha=0.25)

plt.tight_layout()
plt.savefig(f"{output_dir}/04_structural_summary.png", dpi=300)
plt.show()
plt.close()

Create ZIP archive

zip_path = "/content/5IUS_structural_figures.zip"

with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
for filename in os.listdir(output_dir):
z.write(
os.path.join(output_dir, filename),
arcname=filename
)

print("\nAll four figures generated successfully.")
print("Output directory:", output_dir)
print("ZIP archive:", zip_path)

from google.colab import files
files.download(zip_path)
