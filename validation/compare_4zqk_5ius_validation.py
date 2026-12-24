import json

path = "/content/mutation_validation.json"

with open(path, encoding="utf-8") as f:
data = json.load(f)

for pdb in ["4zqk", "5ius"]:
entry = data.get(pdb, {})
mutations = entry.get("mutations", [])

verified = [  
    m for m in mutations  
    if m.get("status") == "verified_difference"  
]  

print(f"\n{pdb.upper()}")  
print("Total mutations:", len(mutations))  
print("Verified differences:", len(verified))  
print("Summary available:", "summary" in entry)
