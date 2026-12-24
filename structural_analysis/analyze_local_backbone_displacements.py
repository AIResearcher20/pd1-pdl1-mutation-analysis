from Bio.PDB import MMCIFParser, Superimposer
from Bio.PDB.Polypeptide import is_aa
from Bio.Align import PairwiseAligner
from Bio.SeqUtils import seq1
import numpy as np

parser = MMCIFParser(QUIET=True)

s5 = parser.get_structure("5IUS", "/content/5IUS.cif")
s4 = parser.get_structure("4ZQK", "/content/4ZQK.cif")

chain5 = s5[0]["A"]
chain4 = s4[0]["B"]

def get_residues(chain):
return [
r for r in chain
if is_aa(r, standard=True) and "CA" in r
]

res5 = get_residues(chain5)
res4 = get_residues(chain4)

seq5 = "".join(seq1(r.resname) for r in res5)
seq4 = "".join(seq1(r.resname) for r in res4)

aligner = PairwiseAligner()
aligner.mode = "global"
aligner.match_score = 2
aligner.mismatch_score = -1
aligner.open_gap_score = -5
aligner.extend_gap_score = -0.5

alignment = aligner.align(seq4, seq5)[0]

pairs = []

for block4, block5 in zip(*alignment.aligned):
for i, j in zip(
range(block4[0], block4[1]),
range(block5[0], block5[1])
):
if "CA" in res4[i] and "CA" in res5[j]:
pairs.append((res4[i], res5[j]))

fixed_atoms = [r4["CA"] for r4, r5 in pairs]
moving_atoms = [r5["CA"] for r4, r5 in pairs]

sup = Superimposer()
sup.set_atoms(fixed_atoms, moving_atoms)

sup.apply(chain5.get_atoms())

for position in [74, 132]:
r5 = next(r for r in res5 if r.id[1] == position)
r4 = next(r for r, t in pairs if t.id[1] == position)

print(f"\nPosition {position}")  
print("5IUS:", r5.resname, "4ZQK:", r4.resname)  

for atom_name in ["N", "CA", "C", "CB"]:  
    if atom_name in r5 and atom_name in r4:  
        d = r5[atom_name] - r4[atom_name]  
        print(f"{atom_name} displacement: {d:.3f} Å")

print("\nGlobal RMSD:", round(sup.rms, 4), "Å")
