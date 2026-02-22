# Heterostructure Builder

Build commensurate 2D heterostructures (e.g. graphene/BN bilayers) by lattice matching with the Zur–McGill (ZSL) algorithm, then stack layers and add vacuum for DFT or other simulations.

## Features

- **Lattice matching**: Finds commensurate supercells for two 2D layers within mismatch and angle tolerances (pymatgen ZSL).
- **Stacking**: Aligns in-plane lattices and stacks layers with a chosen interlayer distance.
- **Vacuum**: Adds vacuum along the out-of-plane direction for slab calculations.
- **Output**: Writes POSCAR (VASP), CIF, and a strain/match report.

## Requirements

- Python 3.8+
- [pymatgen](https://pymatgen.org/)
- numpy
- PyYAML

## Setup

```bash
# Optional: use a conda environment (e.g. materials-sim)
conda activate materials-sim

# Install dependencies
pip install -r env/requirements.txt
```

## Quick start

1. Put your layer CIF files in `cifs/` (e.g. `graphene.cif`, `bn.cif`).
2. Edit `inputs/stack.yaml` to set layer filenames and matching/stacking parameters.
3. Run:

```bash
python run.py
```

Outputs are written to `outputs/graphene_bn/` (POSCAR, structure.cif, strain_report.txt). You can change the output directory in `run.py`.

## Input: `inputs/stack.yaml`

| Parameter | Description |
|-----------|-------------|
| `layer_A` | CIF filename for the first (bottom) layer (in `cifs/`). |
| `layer_B` | CIF filename for the second (top) layer (in `cifs/`). |
| `max_mismatch` | Relative lattice mismatch tolerance (e.g. `0.01` = 1%). |
| `max_area` | Maximum supercell area (multiples of unit-cell area) to search. |
| `max_angle_diff` | Angle tolerance in degrees between matched lattices. |
| `interlayer_distance` | Vertical separation between layers (Å). |
| `vacuum` | Extra vacuum added along *c* (Å). |
| `twist_angle` | Reserved for future use (twist between layers). |

## Project structure

### Root

| File / folder | Purpose |
|---------------|---------|
| **`run.py`** | Main entry point: loads config and CIFs, builds heterostructure, adds vacuum, writes POSCAR/CIF and strain report. |
| **`inputs/`** | Input configuration. |
| **`cifs/`** | CIF files for each 2D layer (referenced by `inputs/stack.yaml`). |
| **`scripts/`** | Core logic: lattice matching, building, and utilities. |
| **`outputs/`** | Generated structures and reports (e.g. `outputs/graphene_bn/`). |
| **`env/`** | Python environment (e.g. `requirements.txt`). |

### `inputs/`

| File | Purpose |
|------|---------|
| **`stack.yaml`** | Defines which layers to use (`layer_A`, `layer_B`) and all matching/stacking parameters (mismatch, area, angles, interlayer distance, vacuum). |
| **`dft_defaults.yaml`** | Optional DFT run settings (e.g. VASP tags like ISIF, ENCUT, vdW); not read by `run.py` by default. |

### `scripts/`

| File | Purpose |
|------|---------|
| **`lattice_match.py`** | Wraps pymatgen’s ZSL generator: finds commensurate supercell transformations for two 2D lattices within given mismatch and angle tolerances. Returns the first ZSL match (film/substrate transformations). |
| **`build_heterostructure.py`** | Builds the heterostructure: applies ZSL supercell matrices to both layers, enforces the same in-plane lattice (layer B aligned to layer A), stacks layer B above layer A with the given interlayer distance, and returns the combined structure plus the ZSL match object. |
| **`utils.py`** | Utility to add vacuum along *c*: returns a new structure with the same *a*, *b* and in-plane angles but *c* increased by the given vacuum (Å). |

### `cifs/`

| Contents | Purpose |
|----------|---------|
| **`graphene.cif`**, **`bn.cif`** (or your own) | Unit-cell (or small-cell) CIFs for each 2D material. Names must match `layer_A` and `layer_B` in `inputs/stack.yaml`. |

### `outputs/`

| Typical contents | Purpose |
|------------------|---------|
| **`outputs/<name>/POSCAR`** | VASP 5 POSCAR of the final slab (with vacuum). |
| **`outputs/<name>/structure.cif`** | Same structure in CIF format. |
| **`outputs/<name>/strain_report.txt`** | Text dump of the ZSL match (supercell vectors, transformations). |

### `env/`

| File | Purpose |
|------|---------|
| **`requirements.txt`** | Python dependencies: `pymatgen`, `numpy`, `pyyaml`. |

## Changing the output directory

In `run.py`, set:

```python
outdir = "outputs/graphene_bn"   # change to e.g. "outputs/moS2_WS2"
```

and ensure the path matches where you want POSCAR, structure.cif, and strain_report.txt.

## References

- Zur and McGill, *Journal of Applied Physics* **55**, 378 (1984) (lattice matching).
- [pymatgen](https://pymatgen.org/), in particular `pymatgen.analysis.interfaces.zsl.ZSLGenerator`.
