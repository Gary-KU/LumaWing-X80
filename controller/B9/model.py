"""X80 Wrist B09, mm. CadQuery 2.6.1, trimesh 5.2.6. Reference top of carrier at Z0."""
from pathlib import Path
import cadquery as q, trimesh as tm, json, math
cq=q
D=Path(__file__).resolve().parent
CAD=D/'CAD'; M=CAD/'meshes'; F=CAD/'A1'
for p in (M,F): p.mkdir(exist_ok=True,parents=True)
B=json.loads((D/'board.json').read_text(encoding='utf-8-sig'))
shell='#EADFCF'; base='#554F49'; orange='#FE761B'; black='#272526'; gray='#434142'; metal='#B4ADB0'; clear='#F1F5FF'
parts=[]; shapes={}; A=q.Assembly(name='WristB9')
P=lambda z:q.Workplane('XY',origin=(0,0,z))
def box(x,y,w,h,z,Z,r=0):
 s=P(z).center(x,y).rect(w,h).extrude(Z-z)
 return s.edges('|Z').fillet(r) if r else s
def cyl(x,y,r,z,Z):return P(z).center(x,y).circle(r).extrude(Z-z)
def comp(items): return q.Workplane('XY').newObject([q.Compound.makeCompound([s.val() for s in items])])
def add(name,s,c,dz=0,pr=False):
 sh=s.val()
 assert sh.isValid(),name
 sh.exportStl(str(M/(name+'.stl')),0.025,0.14,relative=False)
 if pr:
  assert len(sh.Solids())==1,name
  s1=sh.rotate((0,0,0),(1,0,0),180) if pr=='flip' else sh
  b=s1.BoundingBox(); s1=s1.translate((-(b.xmin+b.xmax)/2,-(b.ymin+b.ymax)/2,-b.zmin))
  f=F/(name+'.stl');s1.exportStl(str(f),0.018,0.12,relative=False)
  tr=tm.load(f);assert tr.is_volume,name
  tr.apply_translation([0,0,-tr.bounds[0,2]]);tr.export(f)
 shapes[name]=sh
 parts.append(dict(name=name,stl='meshes/'+name+'.stl',color=c,dz=dz,print=bool(pr)))
 A.add(sh,name=name,color=q.Color(*[int(c[i:i+2],16)/255 for i in (1,3,5)]))
def profile(a,b,k,z,Z,r):
 return P(z).polyline([(-a+k+5,b+15),(a-k-5,b+15),(a,b-k+10),(a,k-b),(a-k,-b),(k-a,-b),(-a,k-b),(-a,b-k+10)]).close().extrude(Z-z).edges('|Z').fillet(r)
holes=[(x-26,17.5-y)for x,y,_ in B['holes']]
# Thermal and electrical envelopes are nominal only. Screw load is taken by four pairs of posts.
lo=profile(28.5,20,4.9,-11.2,0.8,3.5).edges('<Z').chamfer(0.85).edges('>Z').chamfer(.24).cut(profile(26.6,18.1,3.3,-9.6,2,1.0))
hi=profile(28.5,20,4.9,.8,8.9,3.5).edges('>Z').chamfer(1.05).edges('<Z').chamfer(.24).cut(profile(26.6,18.1,3.3,0,6.8,1.0))
for i,(x,y) in enumerate(holes):
 p=cyl(x,y,2.58,-9.61,-1.6).union(q.Workplane('XY').newObject([q.Solid.makeCone(3.48,2.58,1.45,q.Vector(x,y,-9.61))]))

 lo=lo.union(p).cut(cyl(x,y,.83,-8.3,0))
 hi=hi.union(cyl(x,y,2.45,0,7.2)).cut(cyl(x,y,1.22,-1,10)).cut(cyl(x,y,2.22,6.9,10))
 s=cyl(x,y,.8,-7.1,6.9).union(cyl(x,y,1.88,6.9,8.45).edges('>Z').fillet(.38)).cut(P(7.62).center(x,y).polygon(6,1.84).extrude(2))
 add('M2x14_'+str(i+1),s,metal,41)
# USB-C side recess, battery switch and SH harnesses; exit just under PCB
# HanDe USB-C 2P 9x8.8, 0.3 overhang. Vertical stack provisional. Centre socket on window.
lo=lo.cut(box(28,0,5,10.6,-9.02,-3.62).edges('|X').fillet(1.22))
# J5 side-access pocket above USB-C. Keep a solid bridge below the SWD port.
j5_slot=box(27.7,0,4.2,11.5,-.25,4.20).edges('|X').fillet(.50)
lo=lo.cut(j5_slot)
hi=hi.cut(j5_slot)
# Effective 9.6 rail width. Pockets keep clear of resistors under the rear ledge.
for sign in (-1,1):
 lo=lo.union(box(22.75,sign*5.5,7.6,1.4,-9.61,-6.4,.37))
 lo=lo.union(box(18.65,sign*3.75,1.5,1.7,-9.61,-6.55,.29))
 # support ledges touch the unpopulated edges only
 lo=lo.union(box(22.9,sign*3.98,5.8,.86,-9.61,-8.15,.20))
# Direct-mounted radio. Two locating cheeks have 0.45 lateral clearance.
# Only the bare board margins get compliant pads. No hard pressure on ICs.
# Keep supports, adhesive and harnesses out of the antenna end.
rf=next(a for a in B['parts'] if a['ref']=='J4')
rx,ry,rw,rl=rf['x']-26,17.5-rf['y'],16.6,20.5
# Locate the actual carrier edge under the module, not the reference rectangle.
tab=max(17.5-y for x,y in B['outline'] if abs(x-26-rx)<=rw/2+.001)
assert abs(tab-25)<.001 and abs(ry-10.15)<.001
assert 5.6<=ry+rl-tab<=5.7
assert ry+rl-5.2>21.35+2.5+1.5
rad_y=ry+rl-5.2
supports=[]
for sign in (-1,1):
 edge=rx+sign*rw/2
 x=edge-sign*.65
 lo=lo.union(box(x,21.35,1.22,5.0,-9.61,-2.94,.24))
 lo=lo.union(box(edge+sign*1.15,21.35,1.4,5.0,-9.61,-1.76,.28).edges('>Z').chamfer(.24))
 lo=lo.union(box(edge+sign*.25,21.35,2.95,5.0,-9.61,-4.4,.35))
 supports.append(box(x,21.35,1.18,4.7,-2.94,-2.44,.23))
add('RF_cushions',comp(supports),'#D8D2BE',-29)
# Motor pocket; axes defined on the PCB top-centred reference, Z in mm.
mx,my=8,-11.7
rim=cyl(mx,my,5.21,-9.61,-7.85).cut(cyl(mx,my,4.37,-10,-6)).cut(box(4,my,5,3.8,-10,-6))
lo=lo.union(rim)
add('ERM_tape',cyl(mx,my,3.88,-9.60,-9.40),'#CEAA44',-15)
add('ERM_0830',cyl(mx,my,4,-9.4,-6.4).edges('|Z or >Z').fillet(.16),metal,-15)
add('ERM_insulator',cyl(mx,my,3.69,-6.4,-6.28),gray,-15)
def wirePath(name,pts,c,r=.33):
 path=None
 for a0,a1 in zip(pts,pts[1:]):
  d=q.Vector(*a1)-q.Vector(*a0)
  tube=q.Solid.makeCylinder(r,d.Length,q.Vector(*a0),d)
  if path is None:path=tube
  else:path=path.fuse(q.Solid.makeSphere(r,q.Vector(*a0),angleDegrees1=-90),tube)
 add(name,q.Workplane('XY').newObject([path]),c)
 return round(sum((q.Vector(*a1)-q.Vector(*a0)).Length for a0,a1 in zip(pts,pts[1:])),3)

# Integral lugs for 20 mm wristband, print rear down
for i in (-1,1):
 ear=box(0,i*22+(15 if i>0 else 0),27.8,8,-11.2,-5.6,2.5).edges('>Z').fillet(.9).edges('<Z').chamfer(.65)
 lo=lo.union(ear).cut(box(0,i*21.55+(15 if i>0 else 0),21.8,3.1,-13,-4,.8))
# Battery lateral bumpers, 23 x 19 flat pouch fixed with thin film
for x,y,w,h in [(-11,-10.95,13,1.45),(-11,10.95,13,1.45),(-23.95,0,1.45,13),(1.95,0,1.45,13)]:
 lo=lo.union(box(x,y,w,h,-9.61,-6.3,.5))
add('01_tray',lo,base,-29,True)
# Independent fast-fit coupon cut directly from tray; not an assembly part.
fixture=lo.intersect(box(22.1,0,13,15.2,-13,-1)).translate((-22.1,0,11.2))
fixture.val().exportStl(str(CAD/'USBC-trial.stl'),.018,.12,relative=False)
assert tm.load(CAD/'USBC-trial.stl').is_volume
# Thumb slider upper retention; cap opening, trim ring
jx,jy=-13.5,-.40
hi=hi.cut(box(jx,jy,20.0,20.0,5.7,7.95,.55)).cut(cyl(jx,jy,10.55,5,10))
add('03_bezel',cyl(jx,jy,11.78,8.9,9.54).cut(cyl(jx,jy,10.6,8,10)).edges('>Z').fillet(.19),orange,32,True)
# light well, individual 2.1 mm clear rods
for yy in (jy-7.6,jy+7.6):
 hi=hi.cut(box(-3.57,yy,5.06,5.10,5.6,7.95,.68))
hi=hi.union(box(1,.5,4.28,16.3,1.95,7,1.85))
for i,y in enumerate((6.5,2.5,-1.5,-5.5)):
 hi=hi.cut(cyl(1,y,1.35,1,10))
 add('pipe'+str(i+1),cyl(1,y,1.05,1.95,8.92).union(cyl(1,y,1.69,1.15,1.95)).edges('>Z').fillet(.18),clear,14,i==0)
# A63 soft caps, 6 OD, 3 ID and 4 height. Printed carriers retain the soft caps.
for i,(x,y,col) in enumerate([(13,6.5,'#FAFAF4'),(13,-6.5,black),(0,-13.5,'#DB3329')]):
 hi=hi.cut(cyl(x,y,3.62,5,10))
 k=cyl(x,y,4.4,5.5,6.48).union(cyl(x,y,3.24,6.30,7.96)).cut(cyl(x,y,2.32,5.0,7.12))
 k=k.union(cyl(x,y,1.5,7.7,10.96).edges('>Z').chamfer(.18))
 cap=cyl(x,y,3,7.96,11.96).edges('>Z').chamfer(.89).edges('<Z').fillet(.14).cut(cyl(x,y,1.5,7.3,10.96))
 add('Cap_'+str(i+1),cap,col,20)
 add(['04_up','05_down','06_stop'][i],k,gray,14,True)
 if i<2:
  arr=P(8.46).polyline([(x+6.52+t,y+(1-i*2)*u) for t,u in [(-.5,-2.45),(.5,-2.45),(.5,.54),(1.57,-.47),(2.26,.25),(0,2.54),(-2.26,.25),(-1.57,-.47),(-.5,.54)]]).close().extrude(.44)
  hi=hi.cut(arr);add('Arrow'+str(i),arr,orange if i==0 else gray,26)
# Battery frame around the two charge lights. Pigment on the rim only.
frame=box(1,4.5,5.2,9.10,8.5,8.9,1.65).cut(box(1,4.5,3.82,7.80,8.3,9.1,1.03)).union(box(1,9.23,2.24,.90,8.50,8.9,.21))
hi=hi.cut(frame);add('Battery_icon',frame,gray,26)
# SS12D00G3, manufacturer lists 8.5 x 3.7 x 3 handle. Stem and body height require verification.
sy=13.65
hi=hi.cut(box(0,sy,9.26,4.46,5.5,11,.36))
for sign in (-1,1):
 hi=hi.union(box(sign*4.27,sy,1.73,5.0,4.7,6.05,.24).union(box(sign*4.86,sy,.91,5,5.82,7.1,.20)))
# Inner shoulders 6.81 mm apart retain the case. Cover traps it following dry fit.
swcap=box(0,sy,12,7,8.9,11.36,1.32).cut(box(0,sy,9.26,4.46,8.6,10.20,.36))
swcap=swcap.cut(box(0,sy,5.9,2.75,9.8,13,.42))
add('SW_12_retainer',swcap,gray,32,'flip')
add('SS12D00',box(0,sy,8.5,3.7,6.05,10.05,.29),metal,24)
add('Power_Slider',box(-1.1,sy,2.0,1.7,10.05,13.05,.21),orange,24)
# Optional trial sleeve trimmed to 1.4 mm inner length, bore modeled as installed.
swskin=cyl(-1.1,sy,1.785,11.65,13.05).union(q.Workplane('XY').sphere(1.785).translate((-1.1,sy,13.05)).intersect(box(-1.1,sy,5,5,13.05,15.5)))
swskin=swskin.cut(box(-1.1,sy,2.0,1.7,11.6,13.05,.21))
add('Power_trial_sleeve',swskin,'#F99844',24)
add('Power_lugs',comp([box(x,sy,.54,.35,2.8,6.05) for x in (-2.5,0,2.5)]),metal,24)
add('Power_sleeves',comp([box(x,sy,1.2,1,2.3,4.8,.24).cut(box(x,sy,.64,.46,2.2,5)) for x in (-2.5,0,2.5)]),black,24)
add('Power_unused',box(2.5,sy,1.18,1,2.05,2.3,.24),black,24)
# Debossed stencil strokes, optionally picked out with nonmetallic paint
ink=[]
for x in (0,6.35):
 q0=box(x,25.72,5.14,6.84,8.47,8.9,1.03)
 if x==0:
  for yy in (24.32,27.12):q0=q0.cut(box(x,yy,2.68,1.68,8.3,9,.35))
 else:q0=q0.cut(box(x,25.72,2.68,4.39,8.3,9,.35))
 ink.append(q0)
cross=[]
for i in (-1,1):
 cross.append(P(8.47).polyline([(-6.4+i*2.88,29.14),(-6.4+i*1.31,29.14),(-6.4-i*2.88,22.3),(-6.4-i*1.31,22.3)]).close().extrude(.43))
ink.append(cross[0].union(cross[1]))
for i in (-1,1):
 ink.append(box(i*15.9,25.72,7.6,1.03,8.47,8.90,.50))
for k in ink:hi=hi.cut(k)
add('X80_mark',comp(ink[:3]),gray,26)
add('X80_lines',comp(ink[3:]),orange,26)
hi=hi.cut(cyl(0,-13.5,5.10,.7,6.80))
add('02_lid',hi,shell,26,'flip')

guard=cyl(0,-13.5,5.19,8.9,12.60).cut(cyl(0,-13.5,3.94,8.5,13)).edges('>Z').fillet(.48)
add('07_guard',guard,shell,32,True)
# Adafruit #444. Overall 19x19x9, body split/slider stem below are assumed pending sample check.
# Four wire pads face down. A central 14 mm inspection window opens into a 12.8 mm cable bay.
# Only structural shoulders are bonded, so leads never sit in the adhesive bondline.
sad=box(jx,jy,22.2,22,.1,4.45,1.6).cut(box(jx,jy,19.9,19.9,2.55,5,.45))
sad=sad.cut(box(jx,jy,14.4,14.4,-1,4,1.4)).cut(box(jx,9+jy,12.8,7,-1,6,.4))
for y in (-13.5,13.5):sad=sad.cut(cyl(-22,y,2.88,-1,6))
for yy in (jy-7.6,jy+7.6):
 sad=sad.cut(box(-3.8,yy,4.6,4.65,2.55,6,.68))
# SOT-23 Q2 and pull-up R23 under east shoulder, relieve from below
sad=sad.cut(box(-3.92,6.85,5.5,4.53,-1,1.85,.33)).cut(box(-3.7,2.5,3.92,4.9,-1,1.26,.40))
# Relief for SW3 after shifting the joystick 0.40 mm away from the plug.
sad=sad.cut(box(0,-13.5,7.2,7.2,-1,5,.45))
add('08_cradle',sad,gray,4,True)
add('Slider',box(jx,jy,19,19,2.65,7.55,.9),black,9)
# Conservative trial ears, one side toward LEDs. Model does not assert OEM dimensions.
add('EarEnvelope',comp([cyl(-3.42,yy,1.55,2.85,7.25).cut(cyl(-3.42,yy,.68,2.6,8)).cut(box(jx,jy,19,19,2.4,8,.9)) for yy in (jy-7.6,jy+7.6)]),black,9)
add('SlideDisc' ,cyl(jx,jy,8.05,7.55,8.68).edges('>Z').fillet(.45),gray,9)
add('Thumb',cyl(jx,jy,4.2,8.68,9.75).union(cyl(jx,jy,7,9.75,11.65).edges('|Z or >Z').fillet(.60)).cut(q.Workplane('XY').sphere(22).translate((jx,jy,32.99))),black,38)
# Max 2 mm assumed free translation of the disc. Test real travel and shaft heights before production.
joycap=cyl(jx,jy,8,9.75,12.45).edges('>Z').fillet(.65).cut(cyl(jx,jy,7,9.4,11.65))
add('Thumb_trial_sleeve',joycap,'#4F5154',38)
moving=shapes['SlideDisc'].fuse(shapes['Thumb']).fuse(shapes['Thumb_trial_sleeve'])
sweep=[]
for a in range(0,360,15):
 vec=q.Vector(2*math.cos(math.radians(a)),2*math.sin(math.radians(a)),0)
 sh=moving.translate(vec)
 for n in ['02_lid','03_bezel','07_guard']:
  V=sh.intersect(shapes[n]).Volume()
  if V>.0001:sweep.append([a,n,V])
(CAD/'sweep.json').write_text(json.dumps(dict(radius_mm=2,step_deg=15,overlap_mm3=sweep),indent=2))
print('slider overlap',sweep)

# Main PCB and envelope components from the source of the EDA build
pcb=P(-1.6).polyline([(x-26,17.5-y)for x,y in B['outline']]).close().extrude(1.6)
for x,y in holes:pcb=pcb.cut(cyl(x,y,1.2,-2,1))
pads=[];passive=[];led=[];switch=[];act=[];pins=[];bodies=[];leads=[]
for p in B['parts']:
 x,y=p['x']-26,17.5-p['y']; ref=p['ref']
 for a in p['pads']:
  s,t=a['x']-26,17.5-a['y']; z=-1.64 if p['side']=='B' else 0
  pad=box(s,t,a['w'],a['h'],z,z+.04)
  if a.get('drill'):
   bore=cyl(s,t,a['drill']/2,-2,.25)
   pcb=pcb.cut(bore);pad=pad.cut(bore)
   pins.append(box(s,t,.6,.30,-2.05,.04))
  pads.append(pad)
  if ref in ('U1','U3','Q1'):
   assert p['side']=='B'
   leads.append(box(s,t,a['w']*.77,a['h']*.77,-1.765,-1.64))
 if ref=='U2':
  assert p['side']=='T'
  bodies.append(box(x,y,1.60,2.90,.12,1.36,.10))
  for a in p['pads']:leads.append(box(a['x']-26,17.5-a['y'],.78,.63,.04,.12))
 if ref=='Q2':
  bodies.append(box(x,y,3,1.65,.12,1.36,.12))
  for a in p['pads']:leads.append(box(a['x']-26,17.5-a['y'],.63,.78,.04,.12))
 if ref in ('U1','U3','Q1'):
  w,h,th=(3,3,.90) if ref=='U1' else (1.6,2.90,1.20)
  if ref!='U1' and p['w']>p['h']:w,h=h,w
  bodies.append(box(x,y,w,h,-1.64-th,-1.765,.10))
 if ref.startswith('SW'):
  switch.append(box(x,y,6,6,.04,4,.4))
  act.append(cyl(x,y,1.75,4,7))
 elif ref=='D5':
  bodies.append(box(x,y,1.7,2.8,-2.99,-1.765,.1))
  for a in p['pads']:leads.append(box(a['x']-26,17.5-a['y'],.84,.82,-1.765,-1.64))
 elif ref.startswith('D'): led.append(box(x,y,1.6,.8,.04,.76,.1))
 elif ref[0] in 'RC':passive.append(box(x,y,p['w'],p['h'],.04,1.04 if ref.startswith('C') else .58,.07) if p['side']=='T' else box(x,y,p['w'],p['h'],-2.64 if ref.startswith('C') else -2.18,-1.64,.07))
add('Carrier',pcb,'#126C5F')
add('Pads',comp(pads),'#D49D4F')
add('Passives',comp(passive),gray)
add('Switches',comp(switch),metal)
add('Push',comp(act),black)
if pins:add('Pins',comp(pins),metal)
add('Emitters',comp(led),clear)
add('IC_Bodies',comp(bodies),'#1F2429')
add('IC_Leads',comp(leads),metal)

# 9 x 8.8 overall, 1.0 thick PCB tongue at rear. Vendor photo shows two resistors on reverse side.
add('USBC_Board',box(21.55,0,3.5,8.8,-7.90,-6.9,.15),'#156256',-10)
add('USBC_Adhesive',comp([box(21.55,y,3.4,.71,-8.15,-7.90,.16)for y in (-3.98,3.98)]),'#D2C196',-10)
usb=box(26.05,0,5.5,8.8,-7.7,-4.4).edges('|X').fillet(1.24).cut(box(26.8,0,6,8.2,-7.3,-4.8).edges('|X').fillet(.93))
add('USBC',usb,metal,-10)
add('USBC_CC',comp([box(20.9,y,.85,1.65,-8.52,-7.9,.07)for y in (-1.6,1.6)]),gray,-10)
add('USBC_Terminals',comp([box(20.95,y,1.85,2.2,-6.90,-6.84,.12)for y in (-2.5,2.5)]),'#DBB65D',-10)

add('Cell',box(-11,0,23,19,-9.32,-5.32,1.2).edges('>Z or <Z').fillet(.8),'#BEBABA',-13)
add('Cell_fix',box(-11,0,18,14,-9.6,-9.32,1),'#92B3C6',-14)
add('CellTape',box(-11,8.47,21,2,-5.32,-5.22,.28),'#D99528',-13)
# A flexible textile strap is shown folded over the integrated lugs.
def band(x,w,sign):
 pts=[(18,-12.9),(22.2,-12.9),(22.2,-5.2),(26.3,-5.2),(39.55,-12.7),(43,-17),(44.2,-16.15),(40.55,-11.6),(26.7,-3.7),(20.7,-3.7),(20.7,-11.5),(18,-11.5)]
 return q.Workplane('YZ',origin=(x,0,0)).polyline([(sign*y+(15 if sign>0 else 0),z) for y,z in pts]).close().extrude(w).edges('|X').fillet(.51)
add('Strap',comp([band(x,w,i)for i in (-1,1) for x,w in ((-10,1.32),(-8.24,16.48),(8.68,1.32))]),black,-29)
add('Stitch',comp([band(x,.44,i)for i in (-1,1)for x in (-8.68,8.24)]),orange,-29)
# RF assembly envelope. Castellation diameter, terminal length, chip height,
# meander trace and component keep-in geometry are visual assumptions only.
assert len(rf['pads'])==8 and rf['side']=='B'
module=box(rx,ry+rl/2,rw,rl,-2.44,-1.64,.12)
ends=[]
for i,a in enumerate(sorted(rf['pads'],key=lambda p:p['x'])):
 x=a['x']-26
 assert abs(x-rx+7-2*i)<.02 and abs(a['y']-rf['y'])<a['h']/2
 bore=cyl(x,ry,.36,-2.7,-1.62)
 module=module.cut(bore)
 barrel=cyl(x,ry,.36,-2.48,-1.64).intersect(box(x,ry+.4,1,.8,-2.60,-1.6))
 ends.append(barrel.union(box(x,ry+.6,1.04,1.2,-2.48,-2.44)).cut(cyl(x,ry,.31,-2.7,-1.62)))
add('RF_CC2500',module,'#164B93',-13)
add('RF_chips',box(rx,ry+8.3,13.2,12.40,-5.5,-2.44,.16),black,-13)
add('RF_terminals',comp(ends),'#F8B34B',-13)
# Illustrative marker for the antenna zone. NOT antenna artwork for manufacture.
path=[(rx-6.5,rad_y+.38),(rx-6.5,rad_y+4.56)]
for i in range(1,7):
 t=rx-6.5+2.16*i
 path.extend([(t,path[-1][1]),(t,rad_y+(.72 if i%2 else 4.56))])
ant=None
for (a,b),(c,d) in zip(path,path[1:]):
 stroke=box((a+c)/2,(b+d)/2,abs(a-c)+.48,abs(b-d)+.48,-2.475,-2.44)
 ant=stroke if ant is None else ant.union(stroke)
add('RF_antenna_marker',ant,'#E6B44B',-13)
exec((D/'sh7.py').read_text(encoding='utf8'))
exec((D/'leads7.py').read_text(encoding='utf8'))

(CAD/'parts.json').write_text(json.dumps(parts,indent=2))
A.export(str(CAD/'WristB9.step'))
# Full-size CAD interference screening, nominal parts only.
report=[]
for i,(n,a) in enumerate(shapes.items()):
 aa=a.BoundingBox()
 for m,b in list(shapes.items())[i+1:]:
  bb=b.BoundingBox()
  if any(min(getattr(aa,k+'max'),getattr(bb,k+'max'))-max(getattr(aa,k+'min'),getattr(bb,k+'min'))<.0001 for k in 'xyz'):continue
  v=a.intersect(b).Volume()
  if v>.0001: report.append([n,m,round(v,5)])
print('overlap mm^3',report)
(CAD/'overlap.json').write_text(json.dumps(report,indent=2))



tests={}
def test(name,body,candidates):
 vals={k:round(body.intersect(shapes[k]).Volume(),6) for k in candidates}
 tests[name] = vals
for key in ['04_up','05_down','06_stop']:
 cap=shapes['Cap_'+str(['04_up','05_down','06_stop'].index(key)+1)]
 for dz in [.12,.27,.37,.47]:
  test(key+'_'+str(dz),q.Compound.makeCompound([shapes[key],cap]).translate((0,0,-dz)),['02_lid','Switches','07_guard','SW_12_retainer','SS12D00','Passives'])
for i in range(12):
 test('slider_'+str(i),q.Compound.makeCompound([shapes['Power_Slider'],shapes['Power_trial_sleeve']]).translate((i*.20,0,0)),['02_lid','SW_12_retainer'])
for i,(x,y) in enumerate(holes):
 tool=cyl(x,y,1.75,8.45,23.45).union(cyl(x,y,9,23.45,50))
 test('driver_'+str(i+1),tool.val(),['02_lid','Power_Slider','SW_12_retainer','03_bezel','07_guard','04_up','05_down','06_stop','Thumb','Cap_1','Cap_2','Cap_3','Power_trial_sleeve','Thumb_trial_sleeve'])
# Check a straight J5 access corridor across the shell seam and the antenna
# prism through the interior. The latter is a geometry check only, not RF.
probe=box(30,0,7.8,7.25,.04,3.08)
test('swd_access',probe.val(),['01_tray','02_lid','USBC'])
zone=box(rx,rad_y+2.6,rw,5.2,-9.5,6.7)
test('antenna_zone',zone.val(),[k for k in shapes if not k.startswith('RF_')])
print("Failed" , {k:v for k,v in tests.items() if any(v.values())});assert len(tests)==30 and not report and not sweep
assert all(v==0 for check in tests.values() for v in check.values()),tests
(CAD/'fit.json').write_text(json.dumps(dict(assemblies=len(shapes),tests=tests,sh_path_mm=sh_lengths,slider_offset_y_mm=jy,J1_slider_gap_mm=round(shapes["Slider"].distance(shapes["Plug_J1"]),3),RF_antenna_projection_to_tray_mm=round(box(rx,rad_y+2.6,rw,5.2,-2.44,-1.64).val().distance(shapes["01_tray"]),3),RF_mount="J4 direct solder, no harness",RF_overhang_mm=round(ry+rl-tab,2),RF_overlap_mm=round(tab-ry,2),RF_carrier_extension_mm=round(tab-17.5,2),RF_antenna_in_plane_margin_mm=round(rad_y-tab,2),RF_carrier_to_antenna_mm=round(zone.val().distance(shapes['Carrier']),3),RF_IC_to_board_parts_mm=round(min(shapes['RF_CC2500'].distance(shapes[k]) for k in ['IC_Bodies','IC_Leads','Pins','Passives']),3),RF_shell_clearance_mm=round(shapes["RF_CC2500"].distance(shapes["01_tray"]),3)),indent=2))
print('Mechanical checks OK',len(shapes),len(tests))
