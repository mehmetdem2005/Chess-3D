import bpy, bmesh, math, os, sys, json
from mathutils import Vector
from math import sin,cos,pi
# Foot in original modelling coordinates: +Z up, -Y forward.
# Standalone asset generated in a normalized local frame and fitted to original foot.
out=os.environ.get("FOOT_OUTPUT","output")
os.makedirs(out,exist_ok=True)
args=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
source=args[0] if args else None
bpy.ops.wm.read_factory_settings(use_empty=True)
parts=[]
def mesh(name,vs,fs):
    m=bpy.data.meshes.new(name);m.from_pydata(vs,[],fs);m.update()
    o=bpy.data.objects.new(name,m);bpy.context.collection.objects.link(o)
    bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(m);bm.free()
    return o
def sweep(name,sections,n=16):
    vs=[];fs=[]
    for k,(x,y,z,rx,rz) in enumerate(sections):
        if k==0: dx,dy=sections[1][0]-x,sections[1][1]-y
        elif k==len(sections)-1: dx,dy=x-sections[k-1][0],y-sections[k-1][1]
        else: dx,dy=sections[k+1][0]-sections[k-1][0],sections[k+1][1]-sections[k-1][1]
        l=math.hypot(dx,dy); ux,uy=-dy/l,dx/l
        for j in range(n):
            a=2*pi*j/n;vs.append((x+rx*cos(a)*ux,y+rx*cos(a)*uy,z+rz*sin(a)))
    for k in range(len(sections)-1):
        for j in range(n):fs.append((k*n+j,k*n+(j+1)%n,(k+1)*n+(j+1)%n,(k+1)*n+j))
    fs += [tuple(reversed(range(n))),tuple((len(sections)-1)*n+j for j in range(n))]
    return mesh(name,vs,fs)
def ell(name,loc,scale):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16,location=loc)
    o=bpy.context.object;o.name=name;o.scale=scale;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);return o
# Low heel and continuous taper into ankle, not a straight cylinder.
parts.append(ell("Heel", (0,.075,.105),(.205,.205,.102)))
vs=[];fs=[];n=24
rings=[(.085,.085,.13,.14),(.13,.10,.168,.15),(.20,.115,.153,.137),(.27,.12,.135,.116),(.35,.12,.132,.112),(.395,.12,.128,.11)]
for z,y,rx,ry in rings:
    for j in range(n):a=2*pi*j/n;vs.append((rx*cos(a),y+ry*sin(a),z))
for k in range(len(rings)-1):
    for j in range(n):fs.append((k*n+j,k*n+(j+1)%n,(k+1)*n+(j+1)%n,(k+1)*n+j))
fs += [tuple(reversed(range(n))),tuple((len(rings)-1)*n+j for j in range(n))]
parts.append(mesh("Ankle",vs,fs))
# Distinct dorsal tendons run from instep to the three toes, all facing forward.
toes=[]
for i,(x,end,r) in enumerate([(-.183,-.49,.076),(0,-.595,.088),(.184,-.535,.079)]):
    sec=[(x*.38,.13,.146,r*.95,.108),(x*.68,-.015,.127,r*1.12,.112),
         (x*.90,-.16,.098,r*1.10,.092),(x,-.29,.076,r,.071),
         (x,end+.085,.064,r*.95,.057),(x,end+.027,.057,r*.70,.047),
         (x,end,.051,r*.37,.027)]
    parts.append(sweep("Toe"+str(i),sec));toes.append((x,end,r))
# Low, genuinely thin membrane, concave free edge (shorter centrally).
for a,b in [(toes[0],toes[1]),(toes[1],toes[2])]:
    vs=[];fs=[];nx=13;ny=9
    for j in range(ny):
        t=j/(ny-1)
        for i in range(nx):
            u=i/(nx-1)
            x=(1-u)*a[0]+u*b[0]
            end=(1-u)*(a[1]+.065)+u*(b[1]+.065)+.14*sin(pi*u)**1.25
            y=(1-t)*.055+t*end
            x*=.55+.45*t
            base=.018+.027*(1-t)**2
            thickness=.026+.025*(abs(2*u-1)**2)+.012*(1-t)
            vs.extend([(x,y,base),(x,y,base+thickness)])
    for j in range(ny-1):
        for i in range(nx-1):
            a0=2*(j*nx+i);b0=a0+2;c0=a0+2*nx+2;d0=a0+2*nx
            fs += [(a0,d0,c0,b0),(a0+1,b0+1,c0+1,d0+1)]
    perimeter=[i for i in range(nx)]+[j*nx+nx-1 for j in range(1,ny)]+[(ny-1)*nx+i for i in range(nx-2,-1,-1)]+[j*nx for j in range(ny-2,0,-1)]
    for i,p in enumerate(perimeter):
        q=perimeter[(i+1)%len(perimeter)];fs.append((2*p,2*q,2*q+1,2*p+1))
    parts.append(mesh("Web",vs,fs))
def activate(o):
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
def apply(o,m):
    activate(o);bpy.ops.object.modifier_apply(modifier=m.name)
activate(parts[0])
for p in parts:p.select_set(True)
bpy.ops.object.join();foot=bpy.context.object;foot.name="Penguin_Foot"
# Union overlapping anatomical volumes with Blender's native voxel remesher.
foot.data.remesh_voxel_size=.0085;foot.data.remesh_voxel_adaptivity=0
bpy.ops.object.voxel_remesh()
m=foot.modifiers.new("Surface relax","SMOOTH");m.factor=.55;m.iterations=5;apply(foot,m)
# Keep the editable game mesh within a bounded triangle budget.
m=foot.modifiers.new("Game mesh","DECIMATE");m.ratio=min(1,2200/max(1,len(foot.data.polygons)*2));apply(foot,m)
def material(name,col,rough,bump=False):
    m=bpy.data.materials.new(name);m.diffuse_color=(*col,1);m.use_nodes=True
    n=m.node_tree.nodes;p=n.get("Principled BSDF");p.inputs["Base Color"].default_value=(*col,1);p.inputs["Roughness"].default_value=rough
    if bump:
        tex=n.new("ShaderNodeTexNoise");tex.inputs["Scale"].default_value=75;tex.inputs["Detail"].default_value=2
        ramp=n.new("ShaderNodeValToRGB");ramp.color_ramp.elements[0].position=.18;ramp.color_ramp.elements[0].color=(.055,.041,.036,1);ramp.color_ramp.elements[1].position=.82;ramp.color_ramp.elements[1].color=(.19,.145,.12,1)
        bn=n.new("ShaderNodeBump");bn.inputs["Strength"].default_value=.22;bn.inputs["Distance"].default_value=.007
        l=m.node_tree.links;l.new(tex.outputs["Fac"],ramp.inputs[0]);l.new(ramp.outputs[0],p.inputs["Base Color"]);l.new(tex.outputs["Fac"],bn.inputs["Height"]);l.new(bn.outputs[0],p.inputs["Normal"])
    return m
skin=material("Dark slate brown skin",(.105,.081,.066),.7,True);keratin=material("Dark keratin",(.028,.032,.034),.32)
foot.data.materials.clear();foot.data.materials.append(skin)
for p in foot.data.polygons:p.use_smooth=True
claws=[]
for i,(x,end,r) in enumerate(toes):
    o=sweep("Claw_"+str(i+1),[(x,end+.045,.065,r*.60,.043),(x,end+.01,.061,r*.53,.039),(x,end-.045,.043,r*.40,.028),(x,end-.085,.020,r*.20,.013),(x,end-.104,.010,.002,.002)],12)
    o.data.materials.append(keratin)
    for p in o.data.polygons:p.use_smooth=True
    m=o.modifiers.new("Claw smooth","SUBSURF");m.levels=1;m.render_levels=1
    claws.append(o)
# Mesh manifold diagnostics, before export.
report={}
for o in [foot]+claws:
    bm=bmesh.new();bm.from_mesh(o.data);report[o.name]={"vertices":len(bm.verts),"faces":len(bm.faces),"nonmanifold_edges":sum(not e.is_manifold for e in bm.edges)};bm.free()
    o.data.calc_loop_triangles();report[o.name]["base_triangles"]=len(o.data.loop_triangles)
assert report[foot.name]["nonmanifold_edges"]==0,report
# Basic UVs, retain actual editable native mesh.
for o in [foot]+claws:
    activate(o);bpy.ops.object.mode_set(mode="EDIT");bpy.ops.mesh.select_all(action="SELECT");bpy.ops.uv.smart_project(island_margin=.02);bpy.ops.object.mode_set(mode="OBJECT")
# Save standalone model, then export GLB.
activate(foot)
for o in claws:o.select_set(True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(out+"/penguin_foot.blend"))
bpy.ops.export_scene.gltf(filepath=os.path.abspath(out+"/penguin_foot.glb"),export_format="GLB",use_selection=True)
# Optional original-scene integration: copy the asset into a separately saved file.
if source:
    asset=os.path.abspath(out+"/penguin_foot.blend")
    bpy.ops.wm.open_mainfile(filepath=os.path.abspath(source))
    if bpy.context.object and bpy.context.object.mode!="OBJECT":bpy.ops.object.mode_set(mode="OBJECT")
    old=bpy.data.objects.get("Circle")
    if not old or old.type!="MESH":raise RuntimeError("Original foot Circle missing")
    coords=[old.matrix_world@v.co for v in old.data.vertices]
    mins=[min(v[i] for v in coords) for i in range(3)];maxs=[max(v[i] for v in coords) for i in range(3)]
    with bpy.data.libraries.load(asset,link=False) as (a,b):b.objects=[n for n in a.objects if n=="Penguin_Foot" or n.startswith("Claw_")]
    imported=[o for o in b.objects if o]
    f=next(o for o in imported if o.name.startswith("Penguin_Foot"))
    ref=[f.matrix_world@v.co for v in f.data.vertices]
    lo=[min(v[i] for v in ref) for i in range(3)];hi=[max(v[i] for v in ref) for i in range(3)]
    col=old.users_collection[0]
    for o in imported:
        col.objects.link(o)
        for v in o.data.vertices:
            w=o.matrix_world@v.co
            v.co=[mins[i]+(w[i]-lo[i])*(maxs[i]-mins[i])/(hi[i]-lo[i]) for i in range(3)]
        o.matrix_world.identity()
    old.hide_set(True);old.hide_render=True;old.name="Original_Foot_Backup"
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(out+"/penguin_integrated.blend"))
    bpy.ops.wm.open_mainfile(filepath=asset)
    foot=bpy.data.objects["Penguin_Foot"]
# Real Blender Cycles studio renders.
scene=bpy.context.scene
scene.render.engine="CYCLES";scene.cycles.samples=24;scene.cycles.use_denoising=True
scene.render.resolution_x=1000;scene.render.resolution_y=820;scene.render.resolution_percentage=100
scene.world=bpy.data.worlds.new("Studio");scene.world.use_nodes=True;scene.world.node_tree.nodes["Background"].inputs[0].default_value=(.2,.22,.25,1);scene.world.node_tree.nodes["Background"].inputs[1].default_value=.45
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.008));floor=bpy.context.object;floor.data.materials.append(material("Studio floor",(.22,.25,.29),.85))
def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat("-Z","Y").to_euler()
def light(name,loc,power,size):
    d=bpy.data.lights.new(name,"AREA");d.energy=power;d.shape="DISK";d.size=size;o=bpy.data.objects.new(name,d);scene.collection.objects.link(o);o.location=loc;aim(o,(0,-.15,.1))
light("Key",(-1.4,-1.1,2),130,1.2);light("Fill",(1.5,-.7,1.3),75,1.4);light("Rim",(.2,1.2,1.7),100,1)
d=bpy.data.cameras.new("Camera");cam=bpy.data.objects.new("Camera",d);scene.collection.objects.link(cam);scene.camera=cam;d.type="ORTHO";d.ortho_scale=1.22
for name,pos in [("perspective",(1.18,-1.55,1.12)),("top",(0,-.18,3)),("front",(0,-3,.28))]:
    cam.location=pos;aim(cam,(0,-.17,.11))
    if name=="top":cam.rotation_euler=(0,0,0)
    scene.render.filepath=os.path.abspath(out+"/"+name+".png");bpy.ops.render.render(write_still=True)
with open(out+"/mesh_report.json","w") as f:json.dump(report,f,indent=2)
print("FOOT_REPORT",json.dumps(report))
