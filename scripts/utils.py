"""
Utilities for heterostructure post-processing.

Currently provides add_vacuum: extend the cell along c by a given amount (Å)
so the slab can be used in DFT with vacuum above/below.
"""
from pymatgen.core import Structure


def add_vacuum(structure, vacuum):
    """Return a new structure with vacuum added along c (new c = structure.c + vacuum)."""
    lat = structure.lattice
    new_lat = lat.from_parameters(
        lat.a, lat.b, lat.c + vacuum,
        lat.alpha, lat.beta, lat.gamma
    )
    return Structure(
        new_lat,
        structure.species,
        structure.frac_coords,
        site_properties=structure.site_properties,
    )