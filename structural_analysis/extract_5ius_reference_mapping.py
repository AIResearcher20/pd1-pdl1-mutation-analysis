import json

path = "/content/mutation_validation.json"

with open(path, "r", encoding="utf-8") as f:
data = json.load(f)

records = data["5ius"]["mutations"]

positions = {64, 65, 66, 68, 70, 74, 78, 93, 122, 125, 132}

print("REFERENCE MAPPING INFORMATION\n")

for r in records:
if (
r.get("chain") == "A"
and r.get("auth_seq") in positions
and r.get("status") == "verified_difference"
):
print({
"chain": r.get("chain"),
"position": r.get("auth_seq"),
"observed": r.get("observed"),
"reference": r.get("reference"),
"UniProt": r.get("uniprot_acc"),
"UniProt_position": r.get("uniprot_pos"),
"expected_accession": r.get("expected_uniprot_acc"),
"mapping_method": r.get("mapping_method")
})
