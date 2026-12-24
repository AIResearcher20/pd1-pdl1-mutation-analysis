from Bio.PDB import MMCIFParser
from Bio.SeqUtils import seq1

parser = MMCIFParser(QUIET=True)
structure = parser.get_structure("5IUS", "/content/5IUS.cif")

for chain in structure[0]:
residues = [
r for r in chain
if r.id[0] == " " and r.resname in {
"ALA","ARG","ASN","ASP","CYS","GLN","GLU",
"GLY","HIS","ILE","LEU","LYS","MET","PHE",
"PRO","SER","THR","TRP","TYR","VAL"
}
]

sequence = "".join(seq1(r.resname) for r in residues)  

print(  
    f"\nChain: {chain.id}",  
    f"\nResidues: {len(residues)}",  
    f"\nFirst residues: {sequence[:60]}",  
    f"\nLast residues: {sequence[-30:]}"  
)
