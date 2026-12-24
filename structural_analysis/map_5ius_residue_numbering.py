from Bio.PDB.MMCIF2Dict import MMCIF2Dict

cif = MMCIF2Dict("/content/5IUS.cif")

targets = {64, 65, 66, 68, 70, 74, 78, 93, 122, 125, 132}

auth_chain = cif["_atom_site.auth_asym_id"]
label_chain = cif["_atom_site.label_asym_id"]
auth_seq = cif["_atom_site.auth_seq_id"]
label_seq = cif["_atom_site.label_seq_id"]
comp = cif["_atom_site.label_comp_id"]

for chain in ["A", "B"]:
print(f"\n========== Chain {chain} ==========")
seen = set()

for a, l, s, ls, c in zip(  
    auth_chain, label_chain, auth_seq, label_seq, comp  
):  
    if a == chain and s.lstrip("-").isdigit():  
        pos = int(s)  

        if pos in targets:  
            record = (pos, ls, c)  

            if record not in seen:  
                seen.add(record)  
                print(  
                    f"auth_seq={pos:>4} | "  
                    f"label_seq={ls:>4} | "  
                    f"residue={c}"  
                )
