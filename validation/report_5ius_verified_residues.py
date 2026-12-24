import json

with open("/content/mutation_validation.json", encoding="utf-8") as f:
data = json.load(f)

mutations = data["5ius"]["mutations"]

verified = [
m for m in mutations
if m.get("status") == "verified_difference"
]

unique = {
(
m.get("chain"),
m.get("auth_seq"),
m.get("ins_code")
)
for m in verified
}

print("========== FINAL 5IUS REPORT ==========")
print("Total mutations:", len(mutations))
print("Verified records:", len(verified))
print("Unique verified residues:", len(unique))
print("Duplicate records:", len(verified) - len(unique))

print("\nVerified residue positions:")

for chain, pos, ins in sorted(
unique,
key=lambda x: (x[0] or "", int(x[1]) if x[1] else -1, x[2] or "")
):
print(f"Chain {chain}: {pos} {ins or ''}")

print("\nExpected residues: 11")
print("======================================")
