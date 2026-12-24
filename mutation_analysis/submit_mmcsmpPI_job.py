4ZQK_PD1_PDL1.pdb
PD1_HAC_mutations.txt

from Bio.PDB import MMCIFParser, PDBIO, Select
from Bio.SeqUtils import seq1
import os

parser = MMCIFParser(QUIET=True)
structure = parser.get_structure("4ZQK", "/content/4ZQK.cif")

class ComplexSelect(Select):
def accept_chain(self, chain):
return chain.id in ["A", "B"]

io = PDBIO()
io.set_structure(structure)
io.save("/content/4ZQK_PD1_PDL1.pdb", ComplexSelect())

mutations = [
"V64H",
"L65V",
"N66V",
"Y68H",
"M70E",
"N74G",
"K78T",
"S93A",
"L122V",
"A125V",
"A132I"
]

pd1 = structure[0]["B"]

print("Checking reference residues:")

for mutation in mutations:
wt = mutation[0]
position = int(mutation[1:-1])
mutant = mutation[-1]

residue = pd1[position]  
observed = seq1(residue.resname)  

print(position, observed, "->", mutant)  

if observed != wt:  
    raise ValueError(  
        f"Residue mismatch at {position}: "  
        f"expected {wt}, found {observed}"  
    )

mutation_line = "; ".join(
f"B {mutation}" for mutation in mutations
)

with open(
"/content/PD1_HAC_mutations.txt",
"w"
) as f:
f.write(mutation_line + "\n")

print("\nFiles created successfully.")
print(mutation_line)
