import unittest
from examples.parametric_layout import positions

class LayoutTest(unittest.TestCase):
    def test_spacing(self):
        self.assertEqual(positions(3, 0.5), [(0,0,0), (0.5,0,0), (1,0,0)])

    def test_invalid(self):
        for count, spacing in [(0,1), (101,1), (2,0), (2,float("nan")), (True,1)]:
            with self.subTest(count=count, spacing=spacing):
                with self.assertRaises(ValueError):
                    positions(count, spacing)

if __name__ == "__main__":
    unittest.main()
