import unittest
from types import SimpleNamespace
from examples.mesh_summary import polygon_summary

class MeshSummaryTest(unittest.TestCase):
    def test_mixed_faces(self):
        mesh = SimpleNamespace(vertices=range(8), edges=range(12),
            polygons=[SimpleNamespace(vertices=range(n)) for n in (3,4,4,5)])
        self.assertEqual(polygon_summary(mesh), dict(vertices=8, edges=12,
            faces=4, triangles=1, quads=2, ngons=1))

    def test_empty(self):
        mesh = SimpleNamespace(vertices=[], edges=[], polygons=[])
        self.assertTrue(all(v == 0 for v in polygon_summary(mesh).values()))

if __name__ == "__main__":
    unittest.main()
