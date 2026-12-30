"""Nominal SMxxB-SRSS-TB and SHR harness envelopes, mm. Executed by model.py.
Slots, key and inner nose are illustrative. Pad metal belongs to the PCB.
J5 is shown unplugged for side access. Board coordinates increase downwards.
"""
def _sh7(p):
    ref = p['ref']
    n = int(p['value'][2:4])
    dx, dy = p['out']
    assert (abs(dx), abs(dy)) in ((0, 1), (1, 0))
    side = 1 if p['side'] == 'T' else -1

    def block(u, width, v0, v1, z0, z1, radius=0):
        v = (v0 + v1) / 2
        x = p['x'] - 26 + dx*v + dy*u*side
        y = 17.5 - p['y'] - dy*v + dx*u*side
        w, h = (v1-v0, width) if dx else (width, v1-v0)
        z, Z = (z0, z1) if side > 0 else (-1.6-z1, -1.6-z0)
        return box(x, y, w, h, z, Z, radius)

    seat = block(0, n+2, -1.675, 2.575, .04, 2.90, .10)
    seat = seat.cut(block(0, n+1.10, -.94, 2.80, .40, 2.50, .06))
    seat = seat.cut(block(0, 1.15, .84, 2.80, 2.40, 3.0, .08))
    add('Socket_'+ref, seat, '#EAE4D3')
    if ref == 'J5':
        return
    plug = block(0, n+.78, -.72, 2.80, .55, 2.35, .08)
    plug = plug.union(block(0, n+1, 2.655, 4.575, .26, 2.70, .08))
    plug = plug.union(block(0, .88, 1.28, 3.47, 2.29, 2.95, .07))
    for i in range(n):
        u = i - (n-1)/2
        plug = plug.cut(block(u, .72, 4.25, 4.75, 1.17, 1.93, .05))
    add('Plug_'+ref, plug, '#FCF9EE', 4*side)

for _item7 in B['parts']:
    if _item7['ref'] in ('J1','J2','J3','J5','J6','J7'):
        _sh7(_item7)
del _item7, _sh7
