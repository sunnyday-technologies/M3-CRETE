"""Build the private full-assembly review from the pinned release and the tested C mounts."""
from pathlib import Path
import hashlib
import json
import os
from collections import Counter

import cadquery as cq
import numpy as np

here = Path(__file__).resolve().parent
release = here.parents[1] / "M3-2_Assembly.step"
record = json.loads((here / "verification.json").read_bytes())
corner_file = here / "M3-2_Four_Corner_Interface_Review.step"
part_file = here / "M3-2_Open_R2_Frame_Fit_Candidate_01.step"
output = here / "M3-2_Full_Assembly_C_Local_Review.step"
trial = here / "M3-2_Full_Assembly_C_checking.step"
tags = ("FL", "FR", "RL", "RR")

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def children(group):
    result = {child.name: child for child in group.children}
    assert len(result) == len(group.children)
    return result

def world(node):
    return node.obj.moved(node.loc)

def coordinates(s):
    return sorted(vertex.toTuple() for vertex in s.Vertices())

def matching_geometry(actual, expected):
    # Match world vertices with a spatial tolerance, independent of traversal order.
    from scipy.spatial import cKDTree
    p = np.array(coordinates(actual))
    q = np.array(coordinates(expected))
    assert p.shape == q.shape and len(p)
    err = max(cKDTree(p).query(q)[0].max(), cKDTree(q).query(p)[0].max())
    assert err < 0.00001, err
    assert len(actual.Edges()) == len(expected.Edges())
    assert Counter(face.geomType() for face in actual.Faces()) == Counter(face.geomType() for face in expected.Faces())
    assert abs(actual.Volume() - expected.Volume()) < max(.001, expected.Volume() * 1e-9)
    assert abs(actual.Area() - expected.Area()) < max(.001, expected.Area() * 1e-9)
    return float(err)

assert digest(release) == record["assembly_sha256"]
assert digest(corner_file) == record["review_assembly_sha256"]
assert digest(part_file) == record["candidate_step_sha256"]
assert digest(part_file.with_suffix(".stl")) == record["candidate_stl_sha256"]
source = cq.Assembly.importStep(str(release))
original = children(source)
review = children(cq.Assembly.importStep(str(corner_file)))
mounts = {"zmount_" + tag: world(review["candidate_" + tag]) for tag in tags}
assert len(original) == 158 and len(review) == 42 and set(mounts) <= original.keys()
assert all(child.obj is not None and not child.children for child in original.values())

# Copy only the four tested closed shells into the release's existing solid records.
# A whole-model re-export introduces a new seam vertex on each bottom holder.
# The two pinned STEP files store these mount shapes in world coordinates.
import re
from collections import defaultdict
from datetime import datetime, timezone

entity = re.compile(r"#(\d+)\s*=\s*([^;]+);")
reference = re.compile(r"#(\d+)")

class StepRecords:
    def __init__(self, text):
        self.records = {int(m[1]): m[2] for m in entity.finditer(text)}
        self.parents = defaultdict(list)
        for key, body in self.records.items():
            for ref in set(reference.findall(body)):
                self.parents[int(ref)].append(key)

    def parent(self, key, kind):
        result, = [p for p in self.parents[key] if self.records[p].startswith(kind + "(")]
        return result

    def solid(self, label):
        product, = [k for k, body in self.records.items() if body.startswith("PRODUCT('" + label + "',")]
        form = self.parent(product, "PRODUCT_DEFINITION_FORMATION")
        definition = self.parent(form, "PRODUCT_DEFINITION")
        shape = self.parent(definition, "PRODUCT_DEFINITION_SHAPE")
        binding = self.parent(shape, "SHAPE_DEFINITION_REPRESENTATION")
        owner, rep = map(int, reference.findall(self.records[binding]))
        assert owner == shape
        assert self.records[rep].startswith("ADVANCED_BREP_SHAPE_REPRESENTATION(")
        solid, = [int(ref) for ref in reference.findall(self.records[rep])
                  if self.records[int(ref)].startswith("MANIFOLD_SOLID_BREP(")]
        return solid

release_text = release.read_bytes().decode("ascii")
baseline = StepRecords(release_text)
tested = StepRecords(corner_file.read_bytes().decode("ascii"))
new_ids = {}
new_records = []
shell_changes = {}
def import_entity(key):
    if key not in new_ids:
        new_ids[key] = first_new_id + len(new_ids)
        body = reference.sub(lambda ref: "#" + str(import_entity(int(ref[1]))), tested.records[key])
        new_records.append(f"#{new_ids[key]}={body};")
    return new_ids[key]

first_new_id = max(baseline.records) + 1
for tag in tags:
    target = baseline.solid("zmount_" + tag)
    donor = tested.solid("candidate_" + tag)
    donor_shell, = map(int, reference.findall(tested.records[donor]))
    assert tested.records[donor_shell].startswith("CLOSED_SHELL(")
    shell_changes[target] = f"MANIFOLD_SOLID_BREP('',#{import_entity(donor_shell)})"
assert len(shell_changes) == 4
def replace_shell(match):
    key = int(match[1])
    if key in shell_changes:
        return f"#{key}={shell_changes[key]};"
    return match[0]
merged = entity.sub(replace_shell, release_text)
terminator = "ENDSEC;END-ISO-10303-21;"
assert merged.count(terminator) == 1
merged = merged.replace(terminator, "\n" + "\n".join(new_records) + "\n" + terminator)
old_name = "PRODUCT('M3-2_Assembly','M3-2_Assembly'"
assert merged.count(old_name) == 1
merged = merged.replace(old_name, "PRODUCT('M3_2_Full_Assembly_C_Local_Review','M3_2_Full_Assembly_C_Local_Review'")
date = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")
merged, count = re.subn(r"FILE_NAME\('Open CASCADE Shape Model','[^']+'",
                        f"FILE_NAME('{output.name}','{date}'", merged)
assert count == 1
trial.write_bytes(merged.encode("ascii"))
reopened = children(cq.Assembly.importStep(str(trial)))
assert reopened.keys() == original.keys()
assert len([name for name in reopened if name.startswith("vwheel_")]) == 32
actual = {name: world(node) for name, node in reopened.items()}
max_vertex_error = 0.0
for name, entry in original.items():
    expected = mounts[name] if name in mounts else world(entry)
    max_vertex_error = max(max_vertex_error, matching_geometry(actual[name], expected))
    if entry.color is not None:
        assert np.allclose(reopened[name].color.toTuple(), entry.color.toTuple(), atol=1e-5)

bounds = {name: s.BoundingBox() for name, s in actual.items()}
def boxes_meet(a, b):
    return all(getattr(a, k+"max") + .01 >= getattr(b, k+"min") and
               getattr(b, k+"max") + .01 >= getattr(a, k+"min") for k in "xyz")

def common_volume(a,b):
    value = a.intersect(b)
    assert value.isValid()
    return sum(solid.Volume() for solid in value.Solids())

pairs = {}
for tag in tags:
    name = "zmount_" + tag
    mount = actual[name]
    assert mount.isValid() and len(mount.Solids()) == 1
    assert abs(common_volume(mount, mounts[name]) - mounts[name].Volume()) < .001
    near = {n for n in actual if n != name and boxes_meet(bounds[n], bounds[name])}
    assert near == set(record["corner_results"][tag]["pairs"])
    pairs[tag] = {n: common_volume(mount, actual[n]) for n in sorted(near)}
    assert all(volume < .001 for volume in pairs[tag].values())
    print(tag, "passed", len(near), "nearby pairs", flush=True)

verified = dict(selected="C", scope="Private full-assembly static CAD review",
    source_release_sha256=record["assembly_sha256"], selected_part_sha256=digest(part_file),
    verified_corner_step_sha256=digest(corner_file), full_step_sha256=digest(trial),
    occurrences=len(actual), wheels=32, replacements=sorted(mounts),
    other_occurrences_compared=len(original)-len(mounts), max_vertex_error_mm=max_vertex_error,
    exact_overlap_mm3=pairs)
os.replace(trial, output)
(here / "full-assembly-check.json").write_text(json.dumps(verified, indent=2) + "\n", encoding="utf8")
print(output.name, verified["full_step_sha256"], flush=True)
