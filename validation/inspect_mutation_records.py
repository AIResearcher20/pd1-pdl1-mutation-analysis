import json

with open("/content/mutation_validation.json", encoding="utf-8") as f:
data = json.load(f)

mutations = data["5ius"]["mutations"]

verified = [
m for m in mutations
if m.get("status") == "verified_difference"
]

print("Number of verified records:", len(verified))
print("\nAvailable fields:")
print(list(verified[0].keys()))

print("\nFirst 3 verified records:")

for m in verified[:3]:
print(json.dumps(m, indent=2))
