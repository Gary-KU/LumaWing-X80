from pathlib import Path
import numpy as np,json,struct
from PIL import ImageColor
o=Path(__file__).resolve().parent
v=o/'CAD'
ps=json.loads((v/'parts.json').read_text(encoding='utf-8-sig'))
j=dict(asset=dict(version='2.0',generator='X80 Wrist B9 Internal RF'),scene=0,scenes=[dict(nodes=list(range(len(ps))))],nodes=[],meshes=[],materials=[],accessors=[],bufferViews=[])
buf=bytearray()
for i,p in enumerate(ps):
 m=np.fromfile(v/p['stl'],dtype=[("n","f4",3),("p","f4",(3,3)),("s","u2")],offset=84)['p'].reshape(-1,3)[:,[0,2,1]]*np.array([.001,.001,-.001],'f')
 pos=m.reshape(-1,3,3)
 normals=np.cross(pos[:,1]-pos[:,0],pos[:,2]-pos[:,0])
 norms=np.linalg.norm(normals,axis=1)
 pos=pos[norms>0]
 normals=normals[norms>0]/norms[norms>0,None]
 for ar in [pos.reshape(-1,3),np.repeat(normals,3,axis=0)]:
  k=len(j['bufferViews'])
  j['bufferViews'].append(dict(buffer=0,byteOffset=len(buf),byteLength=ar.nbytes,target=34962))
  j['accessors'].append(dict(bufferView=k,componentType=5126,count=len(ar),type='VEC3',min=ar.min(0).tolist(),max=ar.max(0).tolist()))
  buf.extend(ar.tobytes())
 rgb=[(x/255.)**2.2 for x in ImageColor.getrgb(p['color'])]
 j['materials'].append(dict(doubleSided=True,pbrMetallicRoughness=dict(baseColorFactor=rgb+[1],metallicFactor=.05,roughnessFactor=.61)))
 j['meshes'].append(dict(primitives=[dict(attributes=dict(POSITION=i*2,NORMAL=i*2+1),material=i)]))
 j['nodes'].append(dict(name=p['name'],mesh=i))
j['buffers']=[dict(byteLength=len(buf))]
for e,name in enumerate(['Wrist','Exploded']):
 for n,p in zip(j['nodes'],ps): n['translation']=[0,e*(82 if p['name']=='Power_trial_sleeve' else 84 if p['name']=='Thumb_trial_sleeve' else -46 if p['name']=='RF_cushions' else -4 if p['name'].startswith(('J2_','J3_','J6_','J7_')) else 9 if p['name'].startswith('J1_') else -30 if p['name'].startswith('RF_') else 74 if p['name']=='SW_12_retainer' else {-29:-56,-15:-36,24:60,-13:-26,-14:-33,-10:-9,0:0,4:9,9:17,14:31,20:72,26:54,32:65,38:77,41:82}.get(p['dz'],p['dz']))*.001,0]
 s=json.dumps(j,separators=(',',':'),allow_nan=False).encode();s+=b' '*(-len(s)%4)
 (o/(name+'.glb')).write_bytes(struct.pack('<4sIII4s',b'glTF',2,28+len(s)+len(buf),len(s),b'JSON')+s+struct.pack('<I4s',len(buf),b'BIN\0')+buf)


