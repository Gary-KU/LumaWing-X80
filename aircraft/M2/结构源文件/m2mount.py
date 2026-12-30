"""M2: local X points away from the PCB centre, dimensions in mm."""
from manifold3d import Manifold as M


def wire(s):
    """One illustrative Ø0.8 mm lead, s = -1 or +1. End at arm pad."""
    return [(x, s*y, z) for x, y, z in [
        (-1.20, .58, -6.40), (-1.72, .58, -6.74), (-2.50, .58, -6.86),
        (-5.85, .58, -6.86), (-6.86, .58, -6.18), (-6.94, .58, -4.25),
        (-6.97, 1.78, -3.27), (-8.80, 3.90, -2.95), (-12.10, 4.05, -2.89),
        (-17.90, 5.55, -2.10), (-19.20, 5.55, .38), (-20.70, 4.62, .88),
        (-23., 2.18, .88), (-24.228, 1.4, .455)]]


def improve(m):
    """Accept the unrotated mount, including the twist-lock boss and bore."""
    # Open radial notch under the motor rear face, between the two spars.
    # Feed both leads into the sleeve from above before pushing the can home.
    # The flat print face stays at -7.6, so the slot is accessible from below.
    m -= M.cube((6.7, 2.64, 2.24)).translate((-7.95, -1.32, -8.2))
    # Narrow the midsections of both posts to 1.30 radial wall while
    # retaining the original bearing surfaces and clip engagement geometry.
    for a in (15,32):
        x = (a-40.132)*2**.5
        outer = M.cylinder(3.9,3.35,3.35,96)
        core = M.cylinder(.45,3.35,3.0,96)
        core += M.cylinder(3.0,3.,3.,96).translate((0,0,.45))
        core += M.cylinder(.45,3.,3.35,96).translate((0,0,3.45))
        m -= (outer-core).translate((x,0,-5.18))
    assert m.status().name == 'NoError' and len(m.decompose()) == 1
    return m
