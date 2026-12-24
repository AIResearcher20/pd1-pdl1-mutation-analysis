import json

with open("/content/mutation_validation.json", encoding="utf-8") as f:
data = json.load(f)

report = {}

for pdb in ["4zqk", "5ius"]:
entry = data[pdb]
mutations = entry.get("mutations", [])

verified = [  
    m for m in mutations  
    if m.get("status") == "verified_difference"  
]  

report[pdb] = {  
    "total_mutations": len(mutations),  
    "verified_records": len(verified),  
    "summary": entry.get("summary"),  
    "verified_details": verified  
}

output = "/content/final_validation_summary.json"

with open(output, "w", encoding="utf-8") as f:
json.dump(report, f, indent=2, ensure_ascii=False)

print("Final report saved:", output)
