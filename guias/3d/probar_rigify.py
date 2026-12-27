"""Comprueba que Rigify (gratis, viene con Blender) genera un esqueleto en este equipo."""
import addon_utils
import bpy

bpy.ops.wm.read_factory_settings(use_empty=True)
addon_utils.enable("rigify", default_set=True, handle_error=lambda e: print("error", e))
bpy.ops.object.armature_human_metarig_add()
meta = bpy.context.object
n = len(meta.data.bones)
bpy.ops.pose.rigify_generate()
rig = [o for o in bpy.data.objects if o.type == "ARMATURE" and o is not meta][0]
print("RIGIFY metarig", n, "huesos -> rig", len(rig.pose.bones))
