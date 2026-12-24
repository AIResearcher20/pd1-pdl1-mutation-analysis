!pip -q install biopython

import json
import urllib.request
from Bio.PDB import MMCIFParser, Superimposer
from Bio.SeqUtils import seq1
from Bio.Align import PairwiseAligner

Download reference PD-1 structure

url = "https://files.rcsb.org/download/4ZQK.cif"
reference_file = "/content/4ZQK.cif"

urllib.request.urlretrieve(url, reference_file)

parser = MMCIFParser(QUIET=True)

reference = parser.get_structure("reference", reference_file)
target = parser.get_structure(
"target",
"/content/5IUS.cif"
)

Extract protein sequences

def get_sequence(chain):
residues = [
r for r in chain
if r.id[0] == " " and r.resname in {
"ALA","ARG","ASN","ASP","CYS","GLN","GLU",
"GLY","HIS","ILE","LEU","LYS","MET","PHE",
"PRO","SER","THR","TRP","TYR","VAL"
}
]
sequence = "".join(seq1(r.resname) for r in residues)
return sequence, residues

print("REFERENCE CHAINS")
for chain in reference[0]:
seq, residues = get_sequence(chain)
if len(seq) > 50:
print(chain.id, len(seq), seq[:40])

print("\nTARGET CHAINS")
for chain in target[0]:
seq, residues = get_sequence(chain)
if len(seq) > 50:
print(chain.id, len(seq), seq[:40])

Align PD-1 sequences

aligner = PairwiseAligner()
aligner.mode = "global"
aligner.match_score = 2
aligner.mismatch_score = -1
aligner.open_gap_score = -5
aligner.extend_gap_score = -0.5

target_chain = target[0]["A"]
target_seq, target_res = get_sequence(target_chain)

print("\nTARGET PD-1 CHAIN A LENGTH:", len(target_seq))

for chain in reference[0]:
ref_seq, ref_res = get_sequence(chain)

if len(ref_seq) < 50:  
    continue  

alignment = aligner.align(target_seq, ref_seq)[0]  

print("\nReference chain:", chain.id)  
print("Reference length:", len(ref_seq))  
print("Alignment score:", alignment.score)  
print(alignment)  

# Calculate aligned C-alpha RMSD  
fixed_atoms = []  
moving_atoms = []  

for (t_start, t_end), (r_start, r_end) in zip(  
    *alignment.aligned  
):  
    for ti, ri in zip(  
        range(t_start, t_end),  
        range(r_start, r_end)  
    ):  
        if (  
            "CA" in target_res[ti]  
            and "CA" in ref_res[ri]  
        ):  
            moving_atoms.append(target_res[ti]["CA"])  
            fixed_atoms.append(ref_res[ri]["CA"])  

if len(fixed_atoms) >= 3:  
    sup = Superimposer()  
    sup.set_atoms(fixed_atoms, moving_atoms)  

    print("Aligned CA atoms:", len(fixed_atoms))  
    print("Global RMSD:", round(sup.rms, 4), "Å")
