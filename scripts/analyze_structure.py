#!/usr/bin/env python3
"""
analyze_structure.py - Complete Crystal Structure Symmetry Analysis

Part of the Crystal Structures & Symmetry Tutorial
Dr. Nabil Khossossi | sustai-nabil.com

Usage:
    python analyze_structure.py <structure_file> [--symprec FLOAT]

Examples:
    python analyze_structure.py Si.cif
    python analyze_structure.py POSCAR --symprec 0.01
"""

import sys
import argparse
import numpy as np

try:
    from pymatgen.core import Structure
    from pymatgen.symmetry.analyzer import SpacegroupAnalyzer
except ImportError:
    print("Error: pymatgen is required. Install with: pip install pymatgen")
    sys.exit(1)


def analyze_structure(filename: str, symprec: float = 0.1) -> dict:
    """
    Perform comprehensive symmetry analysis on a crystal structure.
    
    Parameters
    ----------
    filename : str
        Path to structure file (CIF, POSCAR, etc.)
    symprec : float
        Symmetry precision tolerance (default: 0.1)
    
    Returns
    -------
    dict
        Dictionary containing all analysis results
    """
    # Load structure
    try:
        structure = Structure.from_file(filename)
    except Exception as e:
        print(f"Error loading file: {e}")
        return None
    
    # Initialize analyzer
    analyzer = SpacegroupAnalyzer(structure, symprec=symprec)
    
    # Gather results
    results = {
        'filename': filename,
        'formula': structure.composition.reduced_formula,
        'num_atoms': len(structure),
        'volume': structure.volume,
        'density': structure.density,
        'lattice': {
            'a': structure.lattice.a,
            'b': structure.lattice.b,
            'c': structure.lattice.c,
            'alpha': structure.lattice.alpha,
            'beta': structure.lattice.beta,
            'gamma': structure.lattice.gamma,
        },
        'space_group': {
            'symbol': analyzer.get_space_group_symbol(),
            'number': analyzer.get_space_group_number(),
            'hall': analyzer.get_hall(),
        },
        'point_group': analyzer.get_point_group_symbol(),
        'crystal_system': analyzer.get_crystal_system(),
        'lattice_type': analyzer.get_lattice_type(),
        'num_operations': len(analyzer.get_symmetry_operations()),
    }
    
    # Check centrosymmetry
    ops = analyzer.get_symmetry_operations()
    results['centrosymmetric'] = any(
        np.allclose(op.rotation_matrix, -np.eye(3)) and
        np.allclose(op.translation_vector, [0, 0, 0])
        for op in ops
    )
    results['piezoelectric_possible'] = not results['centrosymmetric']
    
    # Wyckoff positions
    sym_dataset = analyzer.get_symmetry_dataset()
    equiv_atoms = sym_dataset['equivalent_atoms']
    wyckoffs = sym_dataset['wyckoffs']
    
    wyckoff_info = []
    seen = set()
    for idx in range(len(structure)):
        if equiv_atoms[idx] not in seen:
            seen.add(equiv_atoms[idx])
            site = structure[idx]
            mult = np.sum(equiv_atoms == equiv_atoms[idx])
            wyckoff_info.append({
                'species': str(site.specie),
                'wyckoff': wyckoffs[idx],
                'multiplicity': int(mult),
                'coords': site.frac_coords.tolist()
            })
    
    results['wyckoff_positions'] = wyckoff_info
    
    return results


def print_results(results: dict):
    """Print analysis results in a formatted way."""
    if results is None:
        return
    
    print("\n" + "=" * 60)
    print(f"STRUCTURE ANALYSIS: {results['filename']}")
    print("=" * 60)
    
    print("\n--- Basic Information ---")
    print(f"Formula: {results['formula']}")
    print(f"Number of atoms: {results['num_atoms']}")
    print(f"Volume: {results['volume']:.3f} Å³")
    print(f"Density: {results['density']:.3f} g/cm³")
    
    print("\n--- Lattice Parameters ---")
    lat = results['lattice']
    print(f"a = {lat['a']:.4f} Å")
    print(f"b = {lat['b']:.4f} Å")
    print(f"c = {lat['c']:.4f} Å")
    print(f"α = {lat['alpha']:.2f}°")
    print(f"β = {lat['beta']:.2f}°")
    print(f"γ = {lat['gamma']:.2f}°")
    
    print("\n--- Symmetry Analysis ---")
    sg = results['space_group']
    print(f"Space group: {sg['symbol']} (No. {sg['number']})")
    print(f"Hall symbol: {sg['hall']}")
    print(f"Point group: {results['point_group']}")
    print(f"Crystal system: {results['crystal_system']}")
    print(f"Bravais lattice: {results['lattice_type']}")
    print(f"Symmetry operations: {results['num_operations']}")
    
    print("\n--- Physical Properties ---")
    print(f"Centrosymmetric: {'Yes' if results['centrosymmetric'] else 'No'}")
    print(f"Piezoelectric possible: {'Yes' if results['piezoelectric_possible'] else 'No'}")
    
    print("\n--- Wyckoff Positions ---")
    for wp in results['wyckoff_positions']:
        coords = [f"{c:.4f}" for c in wp['coords']]
        print(f"  {wp['species']}: {wp['multiplicity']}{wp['wyckoff']} at ({', '.join(coords)})")
    
    print("\n" + "=" * 60)


def main():
    parser = argparse.ArgumentParser(
        description="Analyze crystal structure symmetry",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    python analyze_structure.py NaCl.cif
    python analyze_structure.py POSCAR --symprec 0.01
    python analyze_structure.py structure.cif --symprec 0.001

Supported formats: CIF, POSCAR, CONTCAR, .json, and more.
        """
    )
    parser.add_argument("filename", help="Path to structure file")
    parser.add_argument("--symprec", type=float, default=0.1,
                        help="Symmetry precision tolerance (default: 0.1)")
    parser.add_argument("--json", action="store_true",
                        help="Output results as JSON")
    
    args = parser.parse_args()
    
    results = analyze_structure(args.filename, args.symprec)
    
    if results is None:
        sys.exit(1)
    
    if args.json:
        import json
        print(json.dumps(results, indent=2))
    else:
        print_results(results)


if __name__ == "__main__":
    main()
