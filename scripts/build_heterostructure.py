"""
Build a stacked 2D heterostructure from two layers.

Finds a commensurate lattice match (ZSL), applies supercell transformations
to both layers, enforces the same in-plane lattice, stacks layer B above layer A
with a given interlayer distance, and returns the combined structure and match info.
"""
import numpy as np
from scripts.lattice_match import find_match


def _to_3x3(two_by_two):
    """Convert 2D supercell matrix to 3x3 (identity along c)."""
    t = np.array(two_by_two, dtype=int)
    s = np.eye(3, dtype=int)
    s[:2, :2] = t
    return s


def build(layerA, layerB, params):
    """
    Build a stacked heterostructure from two pymatgen Structures (2D layers).

    Uses ZSL to find commensurate supercells, aligns in-plane lattices, stacks
    layerB above layerA with params['interlayer_distance'], and returns the
    combined structure and the ZSL match object.
    """
    layerA = layerA.copy()
    layerB = layerB.copy()

    match = find_match(
        layerA.lattice,
        layerB.lattice,
        params["max_area"],
        params["max_mismatch"],
        params["max_angle_diff"]
    )

    # ZSLMatch uses film_transformation / substrate_transformation (2x2); layerA=film, layerB=substrate
    layerA.make_supercell(_to_3x3(match.film_transformation))
    layerB.make_supercell(_to_3x3(match.substrate_transformation))

    # Enforce identical in-plane lattice: keep Cartesian positions, change lattice to layerA's
    from pymatgen.core import Structure
    layerB_cart = np.array(layerB.cart_coords)
    layerB_frac_in_A = layerA.lattice.get_fractional_coords(layerB_cart)
    layerB = Structure(
        layerA.lattice,
        layerB.species,
        layerB_frac_in_A,
        site_properties=layerB.site_properties,
    )

    # Stack layers along z
    zmax = max(site.z for site in layerA)
    layerB.translate_sites(
        range(len(layerB)),
        [0, 0, zmax + params["interlayer_distance"]],
        frac_coords=False
    )

    # Combine structures (no __add__ in this pymatgen version)
    all_sites = list(layerA.sites) + list(layerB.sites)
    site_props = None
    if layerA.site_properties and layerB.site_properties and set(layerA.site_properties) == set(layerB.site_properties):
        site_props = {k: list(layerA.site_properties[k]) + list(layerB.site_properties[k]) for k in layerA.site_properties}
    hetero = Structure(
        layerA.lattice,
        [s.species for s in all_sites],
        [s.frac_coords for s in all_sites],
        site_properties=site_props,
    )
    return hetero, match