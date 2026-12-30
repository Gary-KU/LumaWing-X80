import trimesh as tm,zipfile,xml.etree.ElementTree as et
from pathlib import Path
v=Path(__file__).resolve().parent/'CAD'
a=v/'A1'
m=et.Element('model',unit='millimeter',xmlns='http://schemas.microsoft.com/3dmanufacturing/core/2015/02')
et.SubElement(m,'metadata',name='Title').text='X80 Wrist B9 / A1 mechanical set'
r=et.SubElement(m,'resources');b=et.SubElement(m,'build')
files=sorted(a.glob('0*.stl'))+[a/'SW_12_retainer.stl']+[a/'pipe1.stl']*4
assert len(files)==13
places=[(88,155),(164,155),(70,95),(109,95),(139,95),(160,95),(183,95),(80,63),(110,63),(132,63),(148,63),(164,63),(180,63)]
bb=[]
for i,(file,(x,y)) in enumerate(zip(files,places),1):
 t=tm.load(file); assert t.is_volume; t.apply_translation([-t.bounds[:,0].mean(),-t.bounds[:,1].mean(),-t.bounds[0,2]])
 print(file.stem,t.extents.round(2))
 w,h=t.extents[:2];assert x>w/2 and y>h/2 and x+w/2<256 and y+h/2<256
 assert all(abs(xx-x)>(w+ww)/2+3 or abs(yy-y)>(h+hh)/2+3 for xx,yy,ww,hh in bb)
 bb.append((x,y,w,h))
 ob=et.SubElement(r,'object',id=str(i),type='model',name=file.stem if i<=9 else 'pipe'+str(i-9))
 mesh=et.SubElement(ob,'mesh');vs=et.SubElement(mesh,'vertices');fs=et.SubElement(mesh,'triangles')
 for u,vv,z in t.vertices:et.SubElement(vs,'vertex',x=f'{u:.7f}',y=f'{vv:.7f}',z=f'{z:.7f}')
 for u,vv,z in t.faces:et.SubElement(fs,'triangle',v1=str(u),v2=str(vv),v3=str(z))
 et.SubElement(b,'item',objectid=str(i),transform=f'1 0 0 0 1 0 0 0 1 {x} {y} 0')
with zipfile.ZipFile(v/'A1-plate.3mf','w',compression=zipfile.ZIP_DEFLATED) as f:
 f.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
 f.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
 f.writestr('3D/3dmodel.model',et.tostring(m,encoding='UTF-8',xml_declaration=True))
s=tm.load(v/'A1-plate.3mf')
assert len(s.geometry)==13 and all(x.is_volume for x in s.geometry.values())


# Inspect the placed parts after independent 3MF import.
import numpy as np
boxes=[]
for entity in s.graph.nodes_geometry:
 transform,g=s.graph[entity]
 mesh=s.geometry[g].copy().apply_transform(transform)
 lo,hi=mesh.bounds
 assert abs(lo[2])<1e-5 and np.all(lo[:2]>0) and np.all(hi<256)
 assert mesh.area_faces[mesh.triangles[:,:,2].max(axis=1)<.01].sum()>5
 boxes.append((lo,hi))
gaps=[np.linalg.norm(np.maximum(0,np.maximum(a[:2]-d[:2],c[:2]-b[:2]))) for i,(a,b) in enumerate(boxes) for c,d in boxes[:i]]
assert min(gaps)>3
print('B9 3MF | min XY gap mm',round(min(gaps),3),'| limits mm',s.bounds.round(3).tolist())
