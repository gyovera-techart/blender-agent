"""Independent demo: calculate a linear arrangement of points.
No production algorithms or agent instructions are included.
"""
import math

def positions(count, spacing):
    if not isinstance(count, int) or isinstance(count, bool) or not 1 <= count <= 100:
        raise ValueError("count must be an integer from 1 to 100")
    if not math.isfinite(spacing) or spacing <= 0:
        raise ValueError("spacing must be finite and positive")
    return [(i * spacing, 0.0, 0.0) for i in range(count)]

def main():
    import bpy
    # Create a new mesh object; never modify an existing object.
    mesh = bpy.data.meshes.new("Portfolio layout")
    mesh.from_pydata(positions(8, 0.5), [], [])
    mesh.update()
    obj = bpy.data.objects.new("Portfolio layout", mesh)
    bpy.context.collection.objects.link(obj)

if __name__ == "__main__":
    main()
