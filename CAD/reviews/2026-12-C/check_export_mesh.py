"""Verify the binary STL as a welded, oriented closed mesh against the analytic STEP."""
from pathlib import Path
import json
import struct
import numpy as np
import cadquery as cq

here = Path(__file__).resolve().parent
stem = 'M3-2_Open_R2_Frame_Fit_Candidate_01'
raw = (here / (stem + '.stl')).read_bytes()
n, = struct.unpack_from('<I', raw, 80)
assert len(raw) == 84 + n * 50
rec = np.dtype([('normal', '<f4', 3), ('verts', '<f4', (3, 3)), ('attr', '<u2')])
triangles = np.frombuffer(raw, dtype=rec, count=n, offset=84)['verts'].astype(np.float64)
assert np.isfinite(triangles).all()
vertices, inverse = np.unique(triangles.reshape(-1, 3), return_inverse=True, axis=0)
faces = inverse.reshape(-1, 3)
edges = np.concatenate((faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]))
undirected, counts = np.unique(np.sort(edges, axis=1), return_counts=True, axis=0)
assert (counts == 2).all()
assert len(np.unique(edges, axis=0)) == len(edges)
u, v, w = triangles.transpose(1, 0, 2)
areas2 = np.linalg.norm(np.cross(v - u, w - u), axis=1)
assert np.min(areas2) > 0
volume = np.einsum('ij,ij->', u, np.cross(v, w)) / 6
solid = cq.importers.importStep(str(here / (stem + '.step'))).val()
bounds = solid.BoundingBox()
expected = np.array([[getattr(bounds, a + end) for a in 'xyz'] for end in ('min', 'max')])
max_error = np.max(np.abs(np.array([vertices.min(axis=0), vertices.max(axis=0)]) - expected))
relative_error = abs(volume / solid.Volume() - 1)
assert volume > 0 and max_error < .01 and relative_error < .001
record = dict(triangles=n, unique_vertices=len(vertices), undirected_edges=len(undirected),
              each_edge_paired_with_opposite_winding=True, degenerate_triangles=0,
              stl_volume_mm3=volume, step_volume_mm3=solid.Volume(),
              volume_difference_pct=relative_error * 100, max_extent_difference_mm=max_error)
(here / 'mesh-check.json').write_text(json.dumps(record, indent=2), encoding='utf8')
print(json.dumps(record))
