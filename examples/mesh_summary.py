"""Independent synthetic demo: inspect polygon sizes in a Blender mesh.

Run from Blender's Text Editor. Creates no objects and changes no geometry.
This is not the studio's retopology skill or a production validator.
"""
from collections import Counter

def polygon_summary(mesh):
    counts = Counter(len(p.vertices) for p in mesh.polygons)
    return {
        "vertices": len(mesh.vertices),
        "edges": len(mesh.edges),
        "faces": len(mesh.polygons),
        "triangles": counts[3],
        "quads": counts[4],
        "ngons": sum(n for k, n in counts.items() if k > 4),
    }

def main():
    import bpy
    obj = bpy.context.active_object
    if obj is None or obj.type != "MESH":
        raise RuntimeError("Select a mesh object in Object Mode.")
    if obj.mode != "OBJECT":
        raise RuntimeError("Switch to Object Mode.")
    print(polygon_summary(obj.data))

if __name__ == "__main__":
    main()
