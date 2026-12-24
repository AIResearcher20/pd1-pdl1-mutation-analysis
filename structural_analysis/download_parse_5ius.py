
!pip -q install biopython scipy pandas

import os
import copy
import urllib.request
import numpy as np
import pandas as pd

from Bio.PDB import MMCIFParser
from Bio.PDB.SASA import ShrakeRupley
from scipy.spatial.distance import cdist

url = "https://files.rcsb.org/download/5IUS.cif"
cif_path = "/content/5IUS.cif"

urllib.request.urlretrieve(url, cif_path)

parser = MMCIFParser(QUIET=True)
structure = parser.get_structure("5IUS", cif_path)

model = structure[0]

print("Structure downloaded and parsed.")
print("Chains:", [c.id for c in model])
