"""X80 B9 A63 fit gauge, millimetres. Print flat, posts up, as for the plungers.

From the double-clipped end toward the square end: 3.0, 3.1, 3.2 mm.
Use the production filament and slicer settings. Compare seating and retention
on each post, starting at the clipped end. Do not force a tight cap.
"""
from pathlib import Path
import cadquery as cq
import numpy as np
import trimesh


def main():
    output = Path(__file__).resolve().parent / "CAD" / "A63-trial.stl"
    base_z, height, chamfer = 2.4, 3.0, 0.18
    stations = [(-12, 3.0), (0, 3.1), (12, 3.2)]
    outline = [(-18, -3), (-15, -6), (18, -6), (18, 6), (-15, 6), (-18, 3)]
    bar = cq.Workplane("XY").polyline(outline).close().extrude(base_z)
    for x, diameter in stations:
        pin = (cq.Workplane("XY", origin=(x, 0, base_z - 0.2))
               .circle(diameter / 2).extrude(height + 0.2)
               .edges(">Z").chamfer(chamfer))
        bar = bar.union(pin)
    solid = bar.val()
    assert solid.isValid() and len(solid.Solids()) == 1
    solid.exportStl(str(output), 0.008, 0.08, relative=False)
    mesh = trimesh.load_mesh(output)
    assert mesh.is_watertight and mesh.is_volume
    neighbors = [set() for _ in mesh.vertices]
    for a, b in mesh.edges:
        neighbors[a].add(b)
        neighbors[b].add(a)
    visited, stack = {0}, [0]
    while stack:
        new = neighbors[stack.pop()] - visited
        visited.update(new)
        stack.extend(new)
    assert len(visited) == len(mesh.vertices)
    assert np.isclose(mesh.bounds[0, 2], 0)
    assert np.allclose(mesh.extents, [36, 12, base_z + height])
    for x, diameter in stations:
        vertices = mesh.vertices[np.abs(mesh.vertices[:, 0] - x) < 2]
        for z, target in [(base_z, diameter), (base_z + height - chamfer, diameter),
                          (base_z + height, diameter - 2 * chamfer)]:
            rim = vertices[np.isclose(vertices[:, 2], z), :2]
            assert len(rim) > 40
            assert np.allclose(2 * np.linalg.norm(rim - [x, 0], axis=1), target)
    print("Verified single watertight solid, mm", mesh.extents, stations)


if __name__ == "__main__":
    main()
