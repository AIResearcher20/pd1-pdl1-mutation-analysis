from Bio.PDB import MMCIFParser
import numpy as np

parser = MMCIFParser(QUIET=True)

structure = parser.get_structure("5IUS", "/content/5IUS.cif")

pairs = [("A", "C"), ("B", "D")]

for pd1_id, pdl1_id in pairs:

pd1 = structure[0][pd1_id]  
pdl1 = structure[0][pdl1_id]  

glu70 = pd1[70]  
arg125 = pdl1[125]  

oxygen_atoms = [  
    a for a in glu70  
    if a.name in ["OE1", "OE2"]  
]  

nitrogen_atoms = [  
    a for a in arg125  
    if a.name in ["NE", "NH1", "NH2"]  
]  

print(f"\nPD-1 {pd1_id} / PD-L1 {pdl1_id}")  

for oxygen in oxygen_atoms:  
    for nitrogen in nitrogen_atoms:  
        distance = oxygen - nitrogen  

        print(  
            oxygen.name,  
            nitrogen.name,  
            round(distance, 3),  
            "Å"  
        )
