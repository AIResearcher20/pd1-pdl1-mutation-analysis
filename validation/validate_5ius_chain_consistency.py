import json
from collections import defaultdict

path = "/content/mutation_validation.json"

with open(path, encoding="utf-8") as f:
data = json.load(f)

mutations = data["5ius"]["mutations"]

verified = [
m for m in mutations
if m.get("status") == "verified_difference"
]

chains = defaultdict(dict)

for m in verified:
chain = m["chain"]
pos = m["auth_seq"]

chains[chain][pos] = {  
    "observed": m["observed"],  
    "reference": m["reference"],  
    "sifts_pdb": m["sifts_pdb"],  
    "uniprot": m["uniprot_acc"],  
    "uniprot_pos": m["uniprot_pos"],  
    "accession_status": m["accession_status"],  
    "mapping_method": m["mapping_method"]  
}

A = chains["A"]
B = chains["B"]

positions_A = set(A)
positions_B = set(B)

common = positions_A & positions_B

identical = [
pos for pos in common
if A[pos]["observed"] == B[pos]["observed"]
and A[pos]["reference"] == B[pos]["reference"]
]

mapping_ok = all(
m["accession_status"] == "matched"
and m["mapping_method"] == "exact"
for m in verified
)

sifts_ok = all(
m["observed"] == m["sifts_pdb"]
and m["observed"] != m["reference"]
for m in verified
)

print("========== 5IUS FINAL CHECK ==========")
print("Chain A positions:", len(positions_A))
print("Chain B positions:", len(positions_B))
print("Common positions:", len(common))
print("Identical differences:", len(identical))
print("UniProt mapping valid:", mapping_ok)
print("SIFTS comparison valid:", sifts_ok)
print("Verified records:", len(verified))

print("\nFINAL POSITIONS:")
for pos in sorted(common, key=int):
print(
pos,
A[pos]["observed"],
"->",
A[pos]["reference"]
)

print("\n======================================")
