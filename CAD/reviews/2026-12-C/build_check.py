"""Construct an independent open-body/frame-tab review part and test its saved STEP."""
from pathlib import Path
import hashlib, json, math, sys
import cadquery as cq
from OCP.BRepAdaptor import BRepAdaptor_Surface
from OCP.GeomAbs import GeomAbs_Cylinder
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common

here=Path(__file__).resolve().parent
cad=here.parents[1]
release=cad/'M3-2_Assembly.step'
sys.path.insert(0,str(cad))
from check_mount_interfaces import pinned, on_axis

def shape(path):
    solids=cq.importers.importStep(str(path)).val().Solids()
    assert len(solids)==1 and solids[0].isValid(), path
    return solids[0]

def vol(s):
    assert s.isValid()
    return sum(x.Volume() for x in s.Solids())

def common(a,b):
    op=BRepAlgoAPI_Common(a.wrapped,b.wrapped)
    op.Build()
    assert op.IsDone()
    return vol(cq.Shape.cast(op.Shape()))

def same_region(a,b):
    # Cut in both directions to detect relocated or missing material.
    return vol(a.cut(b)) + vol(b.cut(a))

def close(a,b):
    return all(getattr(a,k+'max')+.01>=getattr(b,k+'min') and getattr(b,k+'max')+.01>=getattr(a,k+'min') for k in 'xyz')

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def port_axes(s):
    axes=set()
    for f in s.Faces():
        surf=BRepAdaptor_Surface(f.wrapped)
        if surf.GetType()!=GeomAbs_Cylinder:continue
        c=surf.Cylinder()
        if abs(c.Axis().Direction().Y())>.999999 and abs(c.Radius()-3.1)<.001:
            p=c.Location()
            if p.Z()<0:axes.add((round(p.X(),3),round(p.Z(),3)))
    return sorted(axes)

bom=json.loads((cad.parent/'bom/data.json').read_bytes())['reference_assembly']
original_path=cad/'Custom'/bom['new_mount_step_url'].split('/')[-1]
boxed_path=cad/'Custom/Z_NEMA23_Leadscrew_Motor_Mount_M3-2.step'
r2=shape(pinned(original_path,bom['new_mount_step_sha256']))
boxed=shape(pinned(boxed_path,'a3358c179cd3a8ab1e4bc9fb3eaade757556e6547403082d8a6a42a8b9c69556'))
top=cq.Solid.makeBox(200,200,100,(-100,-100,0))
bottom=cq.Solid.makeBox(200,200,100,(-100,-100,-100))
body=r2.intersect(top)
tab=boxed.intersect(bottom)
result=body.fuse(tab).clean()
assert len(result.Solids())==1 and result.isValid()
file=here/'M3-2_Open_R2_Frame_Fit_Candidate_01.step'
cq.exporters.export(result,str(file))
saved=shape(file)
body_delta=same_region(body,saved.intersect(top))
tab_delta=same_region(tab,saved.intersect(bottom))
assert max(body_delta,tab_delta)<.001 and abs(vol(result)-vol(saved))<.001
assert port_axes(saved)==port_axes(boxed) and len(port_axes(saved))>=4
stl=file.with_suffix('.stl')
saved.exportStl(str(stl),tolerance=.015,angularTolerance=.07,ascii=False)
tree=cq.Assembly.importStep(pinned(release,bom['step_sha256']))
parts={c.name:c.obj.moved(c.loc) for c in tree.children}
assert len(parts)==158
bounds={k:s.BoundingBox() for k,s in parts.items()}
checked={}
corner_shapes={}
for corner in ('FL','FR','RL','RR'):
    orig=parts['zmount_'+corner]
    screw=parts['leadscrew_'+corner]
    place=lambda sh:on_axis(sh,screw,corner.startswith('F'))
    assert abs(common(place(boxed),orig)-vol(orig))<.03
    test=place(saved)
    corner_shapes[corner]=test
    rail='cbeam_Yflat_'+('1' if corner.endswith('L') else '11')
    rejected=common(place(r2),parts[rail])
    assert 3359.26<rejected<3359.28
    neighbours={}
    for name,s in parts.items():
        if name=='zmount_'+corner or not close(test.BoundingBox(),bounds[name]):continue
        overlap=common(test,s)
        gap=test.distance(s)
        neighbours[name]={'common_mm3':overlap,'gap_mm':gap}
        assert overlap<.001,(corner,name,overlap)
    assert neighbours[rail]['gap_mm']<.001
    post=next(n for n in neighbours if n.startswith('cbeam_Zpost'))
    assert neighbours[post]['gap_mm']<.001
    assert neighbours['motor_z_'+corner]['gap_mm']<.001
    # Axial witness through the tab and into the actual rail at the six design ports.
    # Verify rail/port registration with a 3 mm diameter witness, not a bolt-fit simulation.
    gauges=[]
    for x,z in [(-30,-10),(-10,-10),(10,-10),(30,-10),(-30,-30),(30,-30)]:
        gauge=place(cq.Solid.makeCylinder(1.5,10,cq.Vector(x,7,z),cq.Vector(0,1,0)))
        v1,v2=common(gauge,test),common(gauge,parts[rail])
        assert max(v1,v2)<.001,(corner,x,z,v1,v2)
        gauges.append([x,z,v1,v2])
    checked[corner]=dict(rejected_R2_rail_mm3=rejected,total_other_occurrences=157,broad_phase_exact=len(neighbours),
        other_bounds_disjoint=157-len(neighbours),pairs=neighbours,port_witness_x_z_tab_mm3_rail_mm3=gauges)
    print(corner, 'clear',len(neighbours),'nearby solids',flush=True)
# Save the four actual corner interfaces together in machine coordinates, with named occurrences.
assembly=cq.Assembly(name='M3_2_R2_four_corner_review')
for tag,s in corner_shapes.items():assembly.add(s,name='candidate_'+tag,color=cq.Color(.91,.50,.15))
for name in sorted(set(n for c in checked.values() for n in c['pairs'])):
    move=parts[name]
    assembly.add(move,name=name,color=cq.Color(.4,.45,.50) if name.startswith('cbeam') else cq.Color(.25,.3,.33))
assembly_path=here/'M3-2_Four_Corner_Interface_Review.step'
assembly.export(str(assembly_path),'STEP')
reopened={c.name:c.obj.moved(c.loc) for c in cq.Assembly.importStep(str(assembly_path)).children}
assert len(reopened)==len(assembly.children)
for tag,s in corner_shapes.items():
    instance=reopened['candidate_'+tag]
    assert instance.isValid() and abs(common(instance,s)-vol(s))<.03
    for n in checked[tag]['pairs']:assert common(instance,reopened[n])<.001,(tag,n)
rec=dict(assembly_sha256=sha(release),boxed_sha256=sha(boxed_path),r2_sha256=sha(original_path),
 candidate_step_sha256=sha(file),candidate_stl_sha256=sha(stl),review_assembly_sha256=sha(assembly_path),
 upper_body_difference_mm3=body_delta,below_floor_difference_mm3=tab_delta,full_tab_cylinder_axes_xz=port_axes(saved),
 volume_mm3=vol(saved),review_assembly_occurrences=len(reopened),corner_results=checked)
(here/'verification.json').write_text(json.dumps(rec,indent=2),encoding='utf-8')
print('Reviewed exchange files reopened and checked.',flush=True)
