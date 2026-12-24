def heavy_atoms(chain):
atoms = []
for residue in chain:
if residue.id[0] != " ":
continue
for atom in residue:
if atom.element not in ("H", "D"):
atoms.append(atom)
return atoms

def analyze_interface(pd1_chain, pdl1_chains):

target_atoms = heavy_atoms(pd1_chain)  

partner_atoms = []  
for chain in pdl1_chains:  
    partner_atoms.extend(heavy_atoms(chain))  

target_coords = np.array([a.coord for a in target_atoms])  
partner_coords = np.array([a.coord for a in partner_atoms])  

distances = cdist(target_coords, partner_coords)  

results = []  

for pos in target_positions:  

    residue_atoms = [  
        (i, atom)  
        for i, atom in enumerate(target_atoms)  
        if atom.get_parent().id[1] == pos  
    ]  

    if not residue_atoms:  
        results.append({  
            "position": pos,  
            "found": False  
        })  
        continue  

    indices = [i for i, atom in residue_atoms]  

    sub = distances[indices, :]  

    results.append({  
        "position": pos,  
        "found": True,  
        "min_distance_A": round(float(sub.min()), 3),  
        "contacts_4A": int(np.sum(sub < 4.0)),  
        "contacts_8A": int(np.sum(sub < 8.0))  
    })  

return results

chain_A = model["A"]
chain_B = model["B"]

partner_chains = [
model[c] for c in ["C", "D"]
if c in model
]

results_A = analyze_interface(chain_A, partner_chains)
results_B = analyze_interface(chain_B, partner_chains)

print("Chain A:", results_A)
print("Chain B:", results_B)
