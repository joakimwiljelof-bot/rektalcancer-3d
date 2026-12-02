import bpy, re, json, os, sys
from pathlib import Path
out=Path(sys.argv[sys.argv.index("--")+1])
out.mkdir(parents=True,exist_ok=True)
pattern=re.compile(r"rectum|rectal|anorect|anal canal|anus|large intestine|intestinal|colon|mesenter|peritone|endopelvic|presacral|rectoprostatic|denonvill|waldeyer|hypogastric|aorta|vena cava|inferior mesenteric|sphincter|puborect|pubo.analis|pubococcy|iliococcy|levator ani|coccygeus|obturator|piriformis|iliac|sacral|sacrum|coccyx|hip bone|ilium|ischium|pubis|prostate|seminal gland|seminal vesicle|urinary bladder|ureter|sigmoid|mesorect|pudendal|psoas|pelvic fascia",re.I)
objects=[o for o in bpy.data.objects if o.type in {"MESH","CURVE","SURFACE"} and (pattern.search(o.name) or (o.data and pattern.search(o.data.name))) and (o.name=="Large intestine.j" or not re.search(r"\.(?:[ijg]|[oe]\d*)$",o.name))]
if not objects: raise RuntimeError("No matching anatomy meshes")
(out/"source-inventory.json").write_text(json.dumps([{"name":o.name,"type":o.type,"data":o.data.name if o.data else None,"in_view_layer":o.name in bpy.context.view_layer.objects} for o in bpy.data.objects],indent=2))
bpy.ops.object.select_all(action="DESELECT")
manifest=[]
for o in objects:
    if o.name not in bpy.context.view_layer.objects: continue
    o.hide_set(False)
    o.hide_viewport=False
    o.select_set(True)
    manifest.append({"name":o.name,"vertices":len(o.data.vertices) if o.type=="MESH" else None,"matrix_world":[list(row) for row in o.matrix_world]})
if not manifest: raise RuntimeError("No selectable meshes")
bpy.ops.export_scene.gltf(filepath=str(out/"pelvis.glb"),export_format="GLB",use_selection=True)
(out/"manifest.json").write_text(json.dumps(manifest,indent=2))
print("Exported",len(manifest),"objects")
