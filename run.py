"""
Main entry point for building 2D heterostructures.

Reads layer CIFs and parameters from inputs/stack.yaml, finds a commensurate
lattice match (ZSL), stacks the two layers with the given interlayer distance,
adds vacuum along c, and writes POSCAR, CIF, and a strain report to outputs/.
"""
import os
import yaml
from pymatgen.core import Structure
from scripts.build_heterostructure import build
from scripts.utils import add_vacuum

with open("inputs/stack.yaml") as f:
    params = yaml.safe_load(f)

layerA = Structure.from_file(f"cifs/{params['layer_A']}")
layerB = Structure.from_file(f"cifs/{params['layer_B']}")

hetero, match = build(layerA, layerB, params)
hetero = add_vacuum(hetero, params["vacuum"])

outdir = "outputs/graphene_bn"
os.makedirs(outdir, exist_ok=True)
hetero.to(f"{outdir}/POSCAR")
hetero.to(f"{outdir}/structure.cif")

with open(f"{outdir}/strain_report.txt", "w") as f:
    f.write(str(match))