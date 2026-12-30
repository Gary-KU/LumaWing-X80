from pathlib import Path
import os,m2mount,m2guard,m2tray
os.chdir(Path(__file__).resolve().parent)
from pathlib import Path
import sys,json,math,numpy as np

import manifold3d as mf,trimesh as tr
M=mf.Manifold;C=mf.CrossSection
D=Path('rebuilt');S=D/'STL';S.mkdir(exist_ok=True,parents=True)
W=Path('rebuilt/assembly'); W.mkdir(exist_ok=True)
def cyl(r,b,t,x=0,y=0,n=96):return M.cylinder(t-b,r,r,n).translate((x,y,b))
def box(x,X,y,Y,z,Z):return M.cube((X-x,Y-y,Z-z)).translate((x,y,z))
def rot(a,v):return v.rotate((0,0,a))
def hull(*s):return M.batch_hull(list(s))
def rod(x,y,X,Y,w,b,t):return hull(*[cyl(w/2,b,t,i,j,24)for i,j in [(x,y),(X,Y)]])
def load(n):
 m=tr.load_mesh(n+'.stl')
 return M(mf.Mesh(np.ascontiguousarray(m.vertices,dtype=np.float32),np.ascontiguousarray(m.faces,dtype=np.uint32)))
def save(s,p,bed=False):
 s=s.simplify(.00001)
 if bed:s=s.mirror((0,1,0));s=s.translate(tuple(-v if i==2 else -(v+s.bounding_box()[i+3])/2 for i,v in enumerate(s.bounding_box()[:3])))
 assert len(s.decompose())==1,(p,len(s.decompose()))
 m=s.to_mesh64();t=tr.Trimesh(m.vert_properties[:,:3],m.tri_verts,process=False)
 t.export(p);q=tr.load_mesh(p)
 assert q.is_volume and len(q.split(only_watertight=False))==1,(p,q.is_volume)
 print(p.name,round(q.volume,2))
axis=40.132
xi,xo=[(k-axis)*2**.5 for k in (15,32)]
def globalize(obj):return rot(45,obj).translate((axis,axis,0))
def sleeve(gap):
 # open finger cage and annular end stop
 b=cyl(5.65,-7.6,10.2)-cyl(4.60,-6,11)-cyl(3.15,-8,-5.9)
 b-=box(0,7,-1.35,1.35,-8,6.2)
 # elastic arms between saw slots
 for a in (0,180):
  cut=box(-3.1,3.1,3.15,7,4.4,5.8)
  for x in (-2.6,2.6):cut+=box(x-.50,x+.50,3.15,7,-5.8,5.4)
  b-=rot(a,cut)
  nose=hull(box(-1.75,1.75,4.60,5.19,.6,4.32),box(-1.75,1.75,gap/2,5.2,1.5,3.32))
  b+=rot(a,nose)
 # ledge and two opposed tabs
 b+=M.cylinder(1.6,5.65,7.25,96).translate((0,0,7.4))-cyl(4.6,7,9.1)
 b+=cyl(7.25,9,10.2)-cyl(4.6,8.9,10.3)
 b+=cyl(5.65,10,13.6)-cyl(4.6,9.9,14)
 for a in [0,180]:b+=rot(a,box(5.1,7.1,-1.3,1.3,12.2,13.6))
 return b
def frame():
 b=M()
 for x in (xi,xo):
  b+=cyl(3.22,-7.6,-.8,x)
 for y in (-2.3,2.3):
  b+=rod(xi,y,xo,y,1.25,-7.6,-5.6)
  b+=rod(xo,y,-4.84,y,1.65,-7.6,-4.5)
 for i in range(3):
  x=xi+3+i*(xo-xi-6)/3
  b+=rod(x,(-1)**i*2.3,x+(xo-xi-6)/3,(-1)**(i+1)*2.3,1.05,-7.6,-6.0)
 for x in (xi,xo):b-=cyl(1.70,-8,0,x)
 return b
def pin(top):
 h=top+.2
 p=box(-2.9,2.9,-.6,.6,-9.2,-7.6)
 for a in [0,180]:
  v=box(.53,1.35,-.6,.6,-7.68,h+.55)
  v+=hull(box(.53,1.86,-.6,.6,h,h+.45),box(.53,.94,-.6,.6,h+1.55,h+1.7))
  p+=rot(a,v)
 return p
def guard():
 b=cyl(31.4,10.2,17.8,n=240)-cyl(30.5,10,18,n=240)
 b+=cyl(8.8,10.2,11.8)
 for a in [0,120,240]:
  b+=rot(a,hull(box(7,7.4,-1.35,1.35,10.2,11.8),box(28,30.99,-.7,.7,10.2,11.8)))
 b-=cyl(6.00,9,14)
 for a in [0,180]:
  b-=rot(a+40,box(4.8,7.68,-1.75,1.75,10,13))
  b+=rot(a-20,box(6.05,8.25,-.55,.55,11.6,13.4))
 return b
mount=sleeve(8.1)+frame();guardpart=guard()
def lock(x):return rot(145,x)
post=lock(cyl(2.94,4.2,10.2,9.45)+box(5.0,9.5,-1.4,1.4,6.2,10.2))
bore=lock(cyl(1.68,4,12,9.45))
mount=(mount+post)-bore
guardpart=(guardpart+lock(cyl(2.94,10.2,11.8,9.45)))-bore
key=lock(pin(0).translate((9.45,0,11.8)))

mount=m2mount.improve(mount)
guardpart=m2guard.lighten(guardpart)
tray=m2tray.improve(load('t9').mirror((0,1,0))).mirror((0,1,0))
save(tray,W/'t.stl')
save(tray,S/'05-Tray-M2.stl',True)
parts={'k':key,'m':mount,'g':guardpart,'i':pin(4.6).translate((xi,0,0)),'o':pin(0).translate((xo,0,0))}
for n,p in parts.items():save(globalize(p),W/(n+'.stl'))
for n,p in [('01-Mount',mount),('02-Clip-short',pin(0).rotate((90,0,0))),('03-Clip-long',pin(4.6).rotate((90,0,0))),('04-Guard',guardpart),('Test-78',sleeve(7.8)),('Test-81',sleeve(8.1)),('Test-84',sleeve(8.4))]:save(p,S/(n+'.stl'),True)
print('PETG g x4',sum(m.volume()for m in parts.values())*.00127*4)
for i in [7.8,8.4]:save(m2mount.improve(((sleeve(i)+frame())+post)-bore),S/('Alt-Mount-'+str(round(i*10))+'.stl'),True)
save(cyl(4,0,.8)-cyl(1.55,-1,1),S/'Test-PCB.stl',True)
save(cyl(3.22,0,6.8)-cyl(1.70,-1,8),S/'Test-Post.stl',True)
# Flow skid: retain 2mm adhesive lands, four feet, slope window ceilings
p=box(-10,10,-9,9,0,1.2)-box(-6,6,-6,6,-1,2)
for y in [-7.55,7.55]:
 p-=rod(-4.45,y,4.45,y,1.0,-.1,1.4)
for side in [-1,1]:
 x=side*9.4
 leg=box(x-.6,x+.6,-9,9,1,7.6)
 aperture=hull(box(x-2,x+2,-5.8,5.8,2.1,3.15),box(x-2,x+2,-2.5,2.5,3,6.25))
 p+=leg-aperture
save(p,S/'06-Flow-16.stl')

