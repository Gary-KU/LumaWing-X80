"""B13 M2 side guard. Coordinates match the local pre-mirror A1 guard."""
import manifold3d as mf


def lighten(g):
    """Retain the A1 bayonet, locking post and spokes, vent only the outer rim."""
    # A 0.96 mm base rail prints flat. The two 45-degree shoulders above
    # each opening narrow the final bridge to 3.6 mm. Leave a continuous
    # 2.16 mm upper rail around the 17 mm reference propeller plane.
    contour = [
        (-3.35, 11.16), (3.35, 11.16), (3.75, 11.56), (3.75, 13.69),
        (1.80, 15.64), (-1.80, 15.64), (-3.75, 13.69), (-3.75, 11.56)
    ]
    cut = (mf.CrossSection([contour]).extrude(4)
           .rotate((90, 0, 90)).translate((30.1, 0, 0)))
    # Seven windows per sector, with a solid web aligned on each of
    # the three radial spokes. Do not alter either mating diameter.
    vents = [cut.rotate((0, 0, (i + 0.5) * 360 / 21)) for i in range(21)]
    result = g - mf.Manifold.batch_boolean(vents, mf.OpType.Add)
    assert result.status() == mf.Error.NoError
    assert len(result.decompose()) == 1
    return result
