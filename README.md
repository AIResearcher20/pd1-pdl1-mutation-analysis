# pd1-pdl1-mutation-analysis

Structural and Computational Analysis of Engineered PD-1 Mutations at the PD-1/PD-L1 Interface

Overview

This repository contains an independent computational research project investigating engineered amino acid substitutions in the PD-1 receptor and their structural context at the PD-1/PD-L1 interface.

The study integrates sequence-level mutation validation, structural comparison, protein–protein interface analysis, local conformational assessment, and computational prediction of mutation-associated effects.

The primary objective is to examine how selected PD-1 substitutions differ between experimentally resolved structures and how these differences relate to the structural organization of the PD-1/PD-L1 interface.

Research Objectives

The project addresses four main questions:

1. How do engineered PD-1 substitutions differ from the reference UniProt sequence?
2. Where are these substitutions located relative to the PD-1/PD-L1 interaction interface?
3. How do local structural features differ between the reference and engineered PD-1 structures?
4. What mutation-associated effects are predicted by computational protein–protein interaction analysis?

Structural Datasets

Two experimentally resolved protein structures were used:

- PDB: 4ZQK — PD-1/PD-L1 complex, with PD-1 represented by chain B and PD-L1 by chain A.
- PDB: 5IUS — Engineered PD-1/PD-L1 complex, with PD-1 represented by chains A and B and PD-L1 by chains C and D.

The two structures were examined using their corresponding chain assignments to distinguish receptor and ligand contributions during structural and interface analyses.

Mutation Validation

PDB residue identities were compared against SIFTS-linked UniProt reference sequences.

The validation analysis identified:

- 4ZQK: 221 residues evaluated, including 220 reference matches and one verified difference.
- 5IUS: 657 residues evaluated, including 633 reference matches, 22 verified differences, and two unmapped residues.

The 22 verified differences in 5IUS correspond to 11 distinct residue positions represented in two PD-1 chains.

The ten substitutions used in the corrected mutation prediction analysis were:

- V64H
- N66V
- Y68H
- M70E
- N74G
- K78T
- C93A
- L122V
- A125V
- A132I

L65V was identified during sequence validation but excluded from the corrected ten-substitution prediction set.

An important distinction concerns residue 93. The engineered structure contains C93A relative to the UniProt reference, whereas the corresponding residue in the 4ZQK structure is serine. Therefore, the computational prediction input represents S93A relative to the observed 4ZQK structure, rather than C93A relative to the canonical UniProt sequence.

Structural Analysis

The structural workflow included:

- Retrieval and parsing of the 5IUS structural coordinates.
- Identification and mapping of target residues.
- Calculation of residue-level solvent-accessible surface area.
- Analysis of atom-pair contacts at the PD-1/PD-L1 interface.
- Comparison of interface contacts across 4ZQK and 5IUS.
- Local backbone displacement analysis following structural superposition.

The global structural comparison between PD-1 chain A of 5IUS and PD-1 chain B of 4ZQK produced a Cα RMSD of approximately 1.27 Å across 106 aligned residues.

Local displacement analysis identified position 74 as the largest observed displacement among the ten selected positions, followed by position 132.

These measurements describe structural differences and do not independently establish changes in receptor affinity or biological activity.

Protein–Protein Interaction Prediction

Mutation-associated effects were evaluated using the mmCSM-PPI computational platform.

The corrected prediction analysis included ten substitutions introduced into PD-1 chain B of the 4ZQK complex.

The submitted prediction returned:

- Job ID: 179808586479
- Overall prediction score: -5.82
- Average distance: 13.39

Individual mutation predictions were also retrieved and preserved for downstream analysis.

The prediction values are reported as computational outputs. Their interpretation requires consideration of the platform's scoring convention and should not be treated as direct experimental measurements of binding affinity.

Interface Analysis

Residue-level interface contacts were examined using a distance threshold of 4 Å, with additional structural contact information evaluated at broader distances.

The analysis highlighted several positions with notable interface involvement, including residues 68, 78, and 132.

Residue 70 also showed a difference in its local contact environment between the reference and engineered structures. In particular, the engineered Glu70 residue displayed closer contacts with PD-L1 than the corresponding Met70 residue in 4ZQK.

The geometric relationship between Glu70 in PD-1 and Arg125 in PD-L1 was additionally examined. The observed interatomic distances were consistent with a possible salt-bridge interaction, although this analysis alone does not establish its energetic contribution.

Repository Organization

pd1-pdl1-mutation-analysis/
│
├── validation/
│   ├── check_5ius_mutation_counts.py
│   ├── inspect_mutation_records.py
│   ├── report_5ius_verified_residues.py
│   ├── validate_5ius_chain_consistency.py
│   ├── compare_4zqk_5ius_validation.py
│   └── generate_final_validation_summary.py
│
├── structural_analysis/
│   ├── download_parse_5ius.py
│   ├── define_target_mutations.py
│   ├── analyze_interface_contacts.py
│   ├── calculate_residue_sasa.py
│   ├── map_5ius_residue_numbering.py
│   ├── generate_5ius_structural_figures.py
│   ├── extract_5ius_reference_mapping.py
│   ├── compare_5ius_4zqk_sequence_structure.py
│   ├── compare_local_residue_displacements.py
│   ├── analyze_local_backbone_displacements.py
│   ├── analyze_mutation_interface_metrics.py
│   └── analyze_glu70_arg125_salt_bridge.py
│
├── mutation_analysis/
│   ├── prepare_mmcsmpPI_inputs.py
│   ├── submit_mmcsmpPI_job.py
│   ├── retrieve_mmcsmpPI_results.py
│   ├── export_mmcsmpPI_results.py
│   ├── plot_individual_mutation_effects.py
│   ├── integrate_structural_energy_results.py
│   └── generate_integrated_results_figures.py
│
├── results/
│
└── README.md

Computational Environment

The analyses were developed primarily in Python using Google Colab.

Key libraries and computational resources included:

- Biopython
- NumPy
- Pandas
- SciPy
- Matplotlib
- py3Dmol
- mmCSM-PPI
- SIFTS and UniProt reference mapping

Interpretation and Limitations

This project is an independent computational investigation.

The results provide structural and computational evidence concerning engineered PD-1 substitutions, but they do not establish experimentally measured binding affinity, biological activity, immune checkpoint inhibition, or therapeutic efficacy.

Computational predictions, structural contact measurements, solvent accessibility, and geometric interaction assessments represent complementary but distinct forms of evidence.

Experimental validation would be required to establish the functional consequences of the investigated substitutions.

Research Status

Independent computational research project.

Structural analysis, mutation validation, interface assessment, and mutation-associated computational prediction have been completed for the current analysis.

Further work may include expanded structural validation, sensitivity analysis, and experimental comparison.
