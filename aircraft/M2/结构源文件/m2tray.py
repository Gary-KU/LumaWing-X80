"""M2 separate 5-pin harness keeper, assembly coordinates (mm).
X left is negative. Y forward is positive. Printed on the original M1 tray.
Thread an open 1.48 x 0.30 soft strap through the new eye before fitting
the tray, then wrap the prewired plug after latching the carrier.
"""
import manifold3d as mf

def _rounded(x, y, w, d, r):
    return (mf.CrossSection.square((w - 2*r, d - 2*r), True)
            .offset(r, quality=24).translate((x,y)))

def improve(t):
    # Join the outside of the left-front battery-strap eye. Its original
    # slot ends at X=-12.13. The new aperture starts at X=-13.30.
    root = _rounded(-14.35, 5.4, 4.10, 5.60, .75)
    pad = _rounded(-18.33, 5.4, 5.78, 3.94, .68)
    deck = mf.CrossSection.batch_hull([root,pad])
    eye = _rounded(-14.10,5.4,1.60,3.15,.48)
    ear = (deck-eye).extrude(1.0).translate((0,0,3.6))
    carrier=(t+ear).simplify(.00001)
    assert carrier.status()==mf.Error.NoError and len(carrier.decompose())==1
    return carrier
