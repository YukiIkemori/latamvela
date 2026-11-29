"""Regression checks for province splits (MenaVela's staged Morocco map tests were dropped with its content)."""
import ast
import itertools
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'site'))
from areamap import inside

try:
    from shapely.geometry import Polygon, box
    from shapely.ops import unary_union
except ImportError:
    Polygon = None

def rings(area):
    return [area['shape'], *area.get('more', [])]


@unittest.skipIf(Polygon is None, 'Shapely is required for geometry checks')
class ProvinceClaimsTests(unittest.TestCase):
    def test_clip_partitions_the_province_shape_and_rejects_overlap(self):
        # Load the pure helper without invoking the builder's CLI or reading its OSM cache.
        path = ROOT / 'tools' / 'area_map_build.py'
        tree = ast.parse(path.read_text())
        function = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'province_claims')
        scope = {'sbox': box}
        exec(compile(ast.Module(body=[function], type_ignores=[]), str(path), 'exec'), scope)
        claims = scope['province_claims']

        province = Polygon([(0, 0), (4, 0), (2, 4), (0, 3)])
        areas = [
            {'id': 'left', 'provinces': ['AA-01'], 'clip': {'AA-01': [0, 0, 2, 4]}},
            {'id': 'right', 'provinces': ['AA-01'], 'clip': {'AA-01': [2, 0, 4, 4]}},
        ]
        result = claims({'AA-01': province}, areas)
        left, right = (result[a['id']]['AA-01'] for a in areas)
        self.assertTrue(left.union(right).equals(province))
        self.assertEqual(left.intersection(right).area, 0)
        self.assertTrue(left.equals(province.intersection(box(0, 0, 2, 4))))
        areas[1]['clip']['AA-01'] = [1, 0, 4, 4]
        with self.assertRaisesRegex(ValueError, 'overlapping claims'):
            claims({'AA-01': province}, areas)
