"""Check nominal STEP distances. Run from Integral with CadQuery 2.6.1.
Pass a STEP path and --stdout to inspect another revision without writing files.
"""
from pathlib import Path
from math import hypot
from functools import lru_cache
import argparse, json, hashlib, re
import cadquery as cq

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("step",type=Path,nargs="?",default=Path(__file__).resolve().parent/"CAD/WristB9.step")
parser.add_argument("--stdout",action="store_true")
args=parser.parse_args()
step=args.step.resolve()
board=step.parents[1]/"board.json"
if not board.exists(): board=step.parents[2]/"board.json"
refs={p["ref"]:p for p in json.loads(board.read_text(encoding="utf-8-sig"))["parts"]}
assembly=cq.Assembly.importStep(str(step))
sets={n:s.toCompound() for n,s in assembly.objects.items() if s.obj is not None}
shapes={}
@lru_cache(None)
def bb(s):
    b=s.BoundingBox()
    return b.xmin,b.ymin,b.xmax,b.ymax,b.zmin,b.zmax

def xy(q):
    return q["x"]-26,17.5-q["y"]

def locate(group,label,p,side,check_dimensions=False):
    x,y=xy(p)
    matches=[]
    for s in sets[group].Solids():
        a,b,c,d,l,h=bb(s)
        if abs((a+c)*.5-x)>.001 or abs((b+d)*.5-y)>.001: continue
        if side=="T" and l<-.001 or side=="B" and h>-1.599: continue
        if check_dimensions and (abs(c-a-p["w"])>.001 or abs(d-b-p["h"])>.001): continue
        matches.append(s)
    if len(matches)!=1:
        raise ValueError(f"{group}/{label}: {len(matches)} matches at STEP x,y {x},{y} side {side}")
    shapes[label]=matches[0]

# Imported STEP names identify assembly groups, unique geometric matches select
# individual solids. Never assume the solid order is unchanged between revisions.
for ref in ("U2","C11","C12","J4"):
    p=refs[ref]
    if ref!="J4":
        locate("IC_Bodies" if ref=="U2" else "Passives",ref,p,p["side"],ref!="U2")
    for pad in p["pads"]:
        suffix=ref+"."+str(pad["num"])
        locate("Pads","pad:"+suffix,pad,p["side"],True)
        if ref=="U2":locate("IC_Leads","pin:"+suffix,pad,p["side"])
u=bb(shapes["U2"])
w,h=u[2]-u[0],u[3]-u[1]
p=refs["U2"]
assert (w>h)==(p["w"]>p["h"]) and 1.45<min(w,h)<1.8 and 2.75<max(w,h)<3.2,("U2 rotation",w,h,p)
rf=bb(sets["RF_CC2500"])
x,y=xy(refs["J4"])
assert max(abs(rf[1]-y),abs((rf[0]+rf[2])/2-x),abs(rf[2]-rf[0]-16.6))<.005
for k in ("RF_CC2500","RF_terminals","Cell","CellTape","02_lid","Switches","Slider","08_cradle","SW_12_retainer","SS12D00","Power_lugs","Power_sleeves","Power_unused"):
    shapes[k]=sets[k]
wires=[name for name in sets if re.match(r"^J[12367]_",name)]
assert len(wires)==12,wires
sockets=[name for name in sets if name.startswith(("Socket_","Plug_"))]
assert len(sockets)==11,sockets
for k in wires+sockets:shapes[k]=sets[k]
local=["U2","C11","C12"]
for ref,p in refs.items():
    if ref in local or p["side"]!=refs["U2"]["side"] or ref[0] not in "RCUDQ": continue
    if min(hypot(p["x"]-refs[f]["x"],p["y"]-refs[f]["y"]) for f in local)>8: continue
    group="Passives" if ref[0] in "RC" else "Emitters" if ref[0]=="D" and ref!="D5" else "IC_Bodies"
    locate(group,ref,p,p["side"])
def xy_lower(a,b):
    l,t,r,z,*_=bb(shapes[a])
    L,T,R,Z,*_=bb(shapes[b])
    return hypot(max(0,L-r,l-R),max(0,T-z,t-Z))

@lru_cache(None)
def distance(a,b):
    return shapes[a].distance(shapes[b])

def closest(A,B):
    pairs=[(a,b) for a in A for b in B if a!=b]
    a,b=min(pairs,key=lambda pair:distance(*pair))
    x,y=min(pairs,key=lambda pair:xy_lower(*pair))
    d=distance(a,b)
    res=dict(nearest_3d=[a,b],gap_mm=round(d,5),
             nearest_xy_envelopes=[x,y],xy_envelope_gap_mm=round(xy_lower(x,y),5))
    if d<1e-6:
        res["overlap_mm3"]=round(shapes[a].intersect(shapes[b]).Volume(),7)
    return res

checks={}
def tags(prefix):return [s for s in shapes if s.startswith(prefix)]
targets={"RF board":["RF_CC2500"],"RF terminals":["RF_terminals"],"J4 pads":tags("pad:J4."),
         "cell":["Cell"],"tape":["CellTape"],"wires":wires,"SH housings":sockets,
         "power switch and leads":["SS12D00","SW_12_retainer","Power_lugs","Power_unused","Power_sleeves"],
         "push buttons":["Switches"],"joystick":["Slider","08_cradle"],"lid":["02_lid"]}
for ref in local:
    for label,B in targets.items():checks[ref+" vs "+label]=closest([ref],B)
    others=[k for k in shapes if re.fullmatch(r"[RCUDQ]\d+",k) and k!=ref]
    checks[ref+" vs nearby bodies"]=closest([ref],others)
    if ref!="U2":
        checks["U2 vs "+ref]=closest(["U2"],[ref])
        checks["U2 pads vs "+ref+" pads"]=closest(tags("pad:U2."),tags("pad:"+ref+"."))
for label in ("RF board","RF terminals","J4 pads","wires","power switch and leads"):
    for pfx in ("pin:U2.","pad:U2."):
        checks[pfx[:-1]+" vs "+label]=closest(tags(pfx),targets[label])
checks["local pads vs J4 pads"]=closest([s for ref in local for s in tags("pad:"+ref+".")],targets["J4 pads"])
data=dict(step=step.name,sha256=hashlib.sha256(step.read_bytes()).hexdigest(),
          notes="STEP solid distances in mm. XY is a conservative lower bound from axis-aligned projected envelopes, exact for rectangular pads. A zero projected gap does not prove contact. Solder, cell swelling and assembly tolerances excluded.",
          positions={k:{"side":refs[k]["side"],"board_xy":[refs[k]["x"],refs[k]["y"]],"step_xmin_ymin_xmax_ymax_zmin_zmax":[round(v,5) for v in bb(shapes[k])]} for k in local},
          checks=checks)
if args.stdout:print(json.dumps(data,ensure_ascii=False))
else:
    path=step.with_name("clearance8.json")
    path.write_text(json.dumps(data,indent=2,ensure_ascii=False),encoding="utf8")
    print(path)
    for k,v in checks.items():print(k,*v["nearest_3d"],v["gap_mm"],"XY lower bound",v["xy_envelope_gap_mm"])
if any(v["gap_mm"]<.00001 for v in checks.values()):raise SystemExit("Review contacting STEP shapes")
