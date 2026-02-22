"""
Lattice matching for 2D heterostructures using the Zur–McGill (ZSL) algorithm.

Uses pymatgen's ZSLGenerator to find commensurate supercell transformations
for two in-plane lattices within given mismatch and angle tolerances.
"""
from pymatgen.analysis.interfaces.zsl import ZSLGenerator


def find_match(lat1, lat2, max_area, max_mismatch, max_angle_diff):
    """
    Find a commensurate lattice match using ZSL.

    Parameters
    ----------
    lat1, lat2 : pymatgen Lattice
        Lattices of the two layers
    max_area : float
        Maximum supercell area
    max_mismatch : float
        Relative lattice mismatch tolerance (e.g. 0.01 = 1%)
    max_angle_diff : float
        Angle tolerance in degrees
    """

    zsl = ZSLGenerator(
        max_area=max_area,
        max_length_tol=max_mismatch,
        max_angle_tol=max_angle_diff
    )

    # IMPORTANT: ZSLGenerator is callable in your pymatgen version
    matches = list(
        zsl(lat1.matrix[:2], lat2.matrix[:2])
    )

    if not matches:
        raise RuntimeError(
            "No commensurate lattice match found.\n"
            "Try increasing max_area or max_mismatch."
        )

    return matches[0]