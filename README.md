# 💎 Crystal Structures & Symmetry Tutorial

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Tutorial](https://img.shields.io/badge/Tutorial-3-green.svg)](https://sustai-nabil.com/tutorial-03/)

A comprehensive, hands-on tutorial for understanding crystal structures and symmetry in computational materials science. Part of the **Fundamentals Series** at [sustai-nabil.com](https://sustai-nabil.com).

## 📚 Overview

This repository contains all code examples, Jupyter notebooks, crystal structure files, and exercises accompanying **Tutorial 3: Crystal Structures & Symmetry**. The tutorial covers:

- Unit cells, lattices, and Miller indices
- The 7 crystal systems and 14 Bravais lattices
- Symmetry operations and point groups (32 types)
- Space groups (230 types) and Hermann-Mauguin notation
- Wyckoff positions and site symmetry
- Reciprocal space and systematic absences
- Structure-property relationships
- Computational analysis with Python

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/nabil-khossossi/crystal-symmetry-tutorial.git
cd crystal-symmetry-tutorial

# Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Launch Jupyter
jupyter notebook
```

### Dependencies

- Python 3.8+
- spglib
- pymatgen
- ase (Atomic Simulation Environment)
- numpy
- matplotlib
- jupyter

## 📁 Repository Structure

```
crystal-symmetry-tutorial/
├── README.md                   # This file
├── requirements.txt            # Python dependencies
├── LICENSE                     # MIT License
│
├── notebooks/                  # Jupyter notebooks (main content)
│   ├── 01_spglib_basics.ipynb           # Symmetry detection fundamentals
│   ├── 02_pymatgen_analysis.ipynb       # Structure analysis with pymatgen
│   ├── 03_crystal_systems.ipynb         # 7 crystal systems exploration
│   ├── 04_bravais_lattices.ipynb        # 14 Bravais lattices
│   ├── 05_point_groups.ipynb            # 32 crystallographic point groups
│   ├── 06_space_groups.ipynb            # 230 space groups
│   ├── 07_wyckoff_positions.ipynb       # Site symmetry and Wyckoff positions
│   ├── 08_systematic_absences.ipynb     # Diffraction and absences
│   ├── 09_structure_properties.ipynb    # Property prediction from symmetry
│   └── 10_complete_workflow.ipynb       # Full analysis workflow
│
├── structures/                 # Example crystal structure files
│   ├── cubic/
│   │   ├── NaCl.cif
│   │   ├── Cu_fcc.cif
│   │   ├── Fe_bcc.cif
│   │   └── Si_diamond.cif
│   ├── hexagonal/
│   │   ├── graphite.cif
│   │   ├── ZnO_wurtzite.cif
│   │   └── Mg_hcp.cif
│   ├── tetragonal/
│   │   ├── TiO2_rutile.cif
│   │   └── BaTiO3_tetragonal.cif
│   └── other/
│       ├── quartz.cif
│       ├── gypsum.cif
│       └── perovskite_SrTiO3.cif
│
├── scripts/                    # Standalone Python scripts
│   ├── analyze_structure.py    # Complete symmetry analysis script
│   ├── find_primitive.py       # Convert to primitive cell
│   ├── compare_structures.py   # Compare two structures
│   └── generate_supercell.py   # Create supercells
│
├── data/                       # Reference data and tables
│   ├── space_groups.csv        # All 230 space groups
│   ├── point_groups.csv        # 32 crystallographic point groups
│   ├── wyckoff_positions.json  # Wyckoff data for common space groups
│   └── systematic_absences.csv # Absence rules
│
├── solutions/                  # Exercise solutions
│   ├── exercise_01_solution.ipynb
│   ├── exercise_02_solution.ipynb
│   └── exercise_03_solution.ipynb
│
└── images/                     # Generated figures
    └── .gitkeep
```

## 📓 Notebooks Overview

| Notebook | Description | Key Concepts |
|----------|-------------|--------------|
| `01_spglib_basics` | Introduction to spglib for symmetry detection | Space group detection, symmetry operations |
| `02_pymatgen_analysis` | Structure analysis with pymatgen | SpacegroupAnalyzer, conventional cells |
| `03_crystal_systems` | Exploring the 7 crystal systems | Unit cell parameters, constraints |
| `04_bravais_lattices` | The 14 Bravais lattices | Centering types, lattice points per cell |
| `05_point_groups` | 32 crystallographic point groups | Hermann-Mauguin notation, symmetry elements |
| `06_space_groups` | 230 space groups | Screw axes, glide planes, notation |
| `07_wyckoff_positions` | Site symmetry and atomic positions | Multiplicity, site symmetry, coordinates |
| `08_systematic_absences` | Diffraction and symmetry | Structure factor, absence rules |
| `09_structure_properties` | Property prediction | Tensors, piezoelectricity, Neumann's principle |
| `10_complete_workflow` | Full analysis from CIF to properties | Integration of all concepts |

## 🔧 Usage Examples

### Quick Symmetry Analysis

```python
import spglib
from pymatgen.core import Structure
from pymatgen.symmetry.analyzer import SpacegroupAnalyzer

# Load structure
structure = Structure.from_file("structures/cubic/NaCl.cif")

# Analyze symmetry
analyzer = SpacegroupAnalyzer(structure)
print(f"Space group: {analyzer.get_space_group_symbol()}")
print(f"Point group: {analyzer.get_point_group_symbol()}")
print(f"Crystal system: {analyzer.get_crystal_system()}")
```

### Command-line Analysis

```bash
python scripts/analyze_structure.py structures/cubic/Si_diamond.cif
```

Output:
```
============================================================
STRUCTURE ANALYSIS: Si_diamond.cif
============================================================
Formula: Si
Space group: Fd-3m (No. 227)
Point group: m-3m
Crystal system: cubic
Lattice type: face-centered
Number of symmetry operations: 192
Centrosymmetric: Yes
Piezoelectric possible: No
============================================================
```

## 📖 Tutorial Link

This repository accompanies the full tutorial available at:
**[https://sustai-nabil.com/tutorial-03/](https://sustai-nabil.com/tutorial-03/)**

The tutorial provides detailed explanations, theory, and context for all the code in this repository.

## 🎯 Learning Path

**Recommended order:**

1. Read the [online tutorial](https://sustai-nabil.com/tutorial-03/) for theory
2. Work through notebooks 01-04 (fundamentals)
3. Complete Exercise 1
4. Work through notebooks 05-07 (symmetry details)
5. Complete Exercise 2
6. Work through notebooks 08-10 (applications)
7. Complete Exercise 3
8. Apply to your own structures!

## 🤝 Contributing

Contributions are welcome! Please feel free to:
- Report bugs or issues
- Suggest improvements
- Add new example structures
- Improve documentation

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Dr. Nabil Khossossi**
- Website: [sustai-nabil.com](https://sustai-nabil.com)
- Institution: DIFFER (Dutch Institute for Fundamental Energy Research)
- Research: AI-accelerated materials discovery

## 📚 Related Tutorials

- [Tutorial 1: Introduction to ASE](https://sustai-nabil.com/tutorial-01/)
- [Tutorial 2: Python Environment Setup](https://sustai-nabil.com/tutorial-02/)
- **Tutorial 3: Crystal Structures & Symmetry** (this repository)
- [Tutorial 4: Advanced VASP Calculations](https://sustai-nabil.com/tutorial-04/) (coming soon)

## 🙏 Acknowledgments

- [spglib](https://spglib.github.io/spglib/) - Symmetry finding library
- [pymatgen](https://pymatgen.org/) - Python Materials Genomics
- [ASE](https://wiki.fysik.dtu.dk/ase/) - Atomic Simulation Environment
- [Bilbao Crystallographic Server](https://www.cryst.ehu.es/) - Reference data

---

⭐ If you find this tutorial helpful, please consider starring the repository!
