sr = ShrakeRupley(n_points=200)

sr.compute(structure, level="R")

def calculate_sasa(chain_id):

original_chain = model[chain_id]  

complex_sasa = {  
    r.id[1]: r.sasa  
    for r in original_chain  
    if r.id[0] == " "  
}  

isolated_chain = copy.deepcopy(original_chain)  

sr.compute(isolated_chain, level="R")  

isolated_sasa = {  
    r.id[1]: r.sasa  
    for r in isolated_chain  
    if r.id[0] == " "  
}  

output = []  

for pos in target_positions:  

    if pos not in complex_sasa:  
        continue  

    free = isolated_sasa[pos]  
    bound = complex_sasa[pos]  

    output.append({  
        "position": pos,  
        "SASA_free": round(free, 2),  
        "SASA_complex": round(bound, 2),  
        "buried_area": round(free - bound, 2)  
    })  

return output

sasa_A = calculate_sasa("A")
sasa_B = calculate_sasa("B")

print("Chain A SASA:", sasa_A)
print("Chain B SASA:", sasa_B)
