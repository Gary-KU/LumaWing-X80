"""B9 mated SH wire envelopes, executed in the Integral/model.py namespace.

Lengths cover the illustrated free runs only, excluding crimp insertion, stripped
ends, assembly slack and strain relief. Module tails and polarities at the loose
end require sample verification. No wire harness is fitted to the RF board.
"""

def _sh_run(name, points, color, r):
    # Tangent circular bends, shortened where the available leg is short.
    p = [q.Vector(*xyz) for xyz in points]
    edges, last = [], p[0]
    for i,(a,b,c) in enumerate(zip(p,p[1:],p[2:])):
        u,v = (b-a).normalized(),(c-b).normalized()
        h = .5*math.acos(max(-1,min(1,u.dot(v))))
        if h < 1.e-6:
            continue
        trim = min(1.5*math.tan(h),.47*(b-a).Length,(.90 if i==len(p)-3 else .47)*(c-b).Length)
        radius = trim/math.tan(h)
        bends.setdefault(name,[]).append(round(radius,4))
        assert radius > r, (name, radius)
        s,e = b-u*trim, b+v*trim
        m = b+(v-u).normalized()*(radius*(1/math.cos(h)-1))
        edges.extend([q.Edge.makeLine(last,s),q.Edge.makeThreePointArc(s,m,e)])
        last = e
    edges.append(q.Edge.makeLine(last,p[-1]))
    path = q.Wire.assembleEdges(edges)
    section = q.Wire.makeCircle(r,p[0],(p[1]-p[0]).normalized())
    shape = q.Solid.sweep(section,[],path,True,False)
    add(name,q.Workplane('XY').newObject([shape]),color)
    return round(path.Length(),3)

def _sh_harness():
    lengths = {}
    colors = {'GND':black, 'VIB_N':black, 'JOY_Y':'#23808A', 'JOY_X':orange}
    nets = {'J1':{'3V3','JOY_X','JOY_Y','GND'}, 'J2':{'VBAT','GND'},
            'J3':{'VBUS','GND'}, 'J6':{'VBAT','VSW'}, 'J7':{'VSW','VIB_N'}}
    axes = {'J1':('T',0,1), 'J2':('B',0,1), 'J3':('B',1,0),
            'J6':('B',0,-1), 'J7':('B',0,1)}
    for p in B['parts']:
        ref = p['ref']
        if ref not in nets:
            continue
        dx,dy = p['out']
        assert (p['side'],dx,dy) == axes[ref], (ref, p['out'])
        signals = [a for a in p['pads'] if a.get('net') in nets[ref]]
        assert {a['net'] for a in signals} == nets[ref] and len(signals)==len(nets[ref])
        cx,cy = p['x']-26,17.5-p['y']
        for a in signals:
            net = a['net']
            name = ref+'_'+net
            assert name not in lengths
            color = colors.get(net,'#DA4833')
            x = cx+dx*4.575 if dx else a['x']-26
            y = cy-dy*4.575 if dy else 17.5-a['y']
            z = 1.55 if p['side']=='T' else -3.15
            r = .28
            if ref == 'J1':
                # Under the slider, protrude only into the cradle's open bay.
                tail = [(x,8.4,z),(x,6.6,.62),(x,2.75,.62),
                        (x,2.75,2.18),(x,5.1,2.37)]
            elif ref == 'J2':
                # Descend onto the tab insulation without cutting into the pouch.
                tail = [(x,5.45,z),(x,5.45,-4.94),(x,8.25,-4.94)]
            elif ref == 'J3':
                # Fan out after clearing the battery bumper. The two unlabelled
                # breakout terminals are assigned in physical cable order.
                k = 1 if y>cy else -1
                tail = [(x+1.4,y,z),(-5.8,y+.5,-3.72),(-2,5.3+.8*k,-4.1),
                        (2,7.25+.85*k,-4.2),(5,6.78+1.1*k,-4.4),
                        (10,2.25+2*k,-5.2),(15.5,2.5*k,-6.56),(20.95,2.5*k,-6.56)]
            elif ref == 'J6':
                # Both wires loop around the carrier edge, terminating at the
                # sleeve entrances. The switch uses centre and left lugs.
                tx = -2.5 if x<cx else 0
                color = orange if net=='VSW' else '#DA4833'
                tail = [(x,20.36,z),(x,21.41,-2.10),(x,21.41,.35),
                        (x,20.15,1.04),(tx,17.4,1.04),(tx,sy,1.04),(tx,sy,2.3)]
            else:
                # Return to the motor through its open rim. The left wire
                # follows the outside lane, continuing to the upper terminal.
                outer = x<cx
                st = my+(.63 if outer else -.63)
                if outer:
                    tail = [(x,-13.18,z),(4.6,-13.88,-3.75),(2.2,-13.88,-4.88),
                            (1.36,-13.25,-5.75),(1.36,st,-7.95),(mx-4.03,st,-7.95)]
                else:
                    tail = [(x,-13.80,z),(5.55,-14.96,-3.88),(3.5,-14.96,-4.90),
                            (2.58,-14.18,-5.92),(2.58,st,-7.95),(mx-4.03,st,-7.95)]
            lengths[name] = _sh_run(name,[(x,y,z)]+tail,color,r)
    assert len(lengths)==12
    return lengths

bends={}
sh_lengths = _sh_harness()
(CAD/"bend_radii_mm.json").write_text(json.dumps(bends,indent=2))
print('SH free runs (mm)', sh_lengths)
