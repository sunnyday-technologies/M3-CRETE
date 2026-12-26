"""Compare boxed and R2 mounts at the four released screw axes (static CAD only).

Run python CAD/check_mount_interfaces.py [path/to/M3-2_Assembly.step].
Exit 0 for clear interfaces, 2 for modeled interference, 1 for invalid input.
"""
import argparse
import hashlib
import json
from pathlib import Path

import cadquery as cq


CAD = Path(__file__).resolve().parent


def pinned(path, digest):
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Expected the released STEP payload at {path}, including Git LFS content")
    return str(path)


def common_volume(a, b):
    common = a.intersect(b)
    if not common.isValid():
        raise ValueError("Invalid intersection geometry")
    return sum(solid.Volume() for solid in common.Solids())


def on_axis(part, screw, front):
    bounds = screw.BoundingBox()
    x = (bounds.xmin + bounds.xmax) / 2
    y = (bounds.ymin + bounds.ymax) / 2
    # Same local shaft centre, mounting height and handedness as m3_2_assembly.py.
    part = part.translate((0, -2, 0))
    if not front:
        part = part.rotate((0, 0, 0), (0, 0, 1), 180)
    return part.translate((x, y, 1000))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("assembly", type=Path, nargs="?", default=CAD / "M3-2_Assembly.step")
    args = parser.parse_args()
    ref = json.loads((CAD.parent / "bom/data.json").read_bytes())["reference_assembly"]
    tree = cq.Assembly.importStep(pinned(args.assembly, ref["step_sha256"]))
    parts = {child.name: child.obj.moved(child.loc) for child in tree.children}
    if len(parts) != ref["occurrences"]:
        raise ValueError("Unexpected assembly occurrence count")
    step = CAD / "Custom" / ref["new_mount_step_url"].split("/")[-1]
    r2 = cq.importers.importStep(pinned(step, ref["new_mount_step_sha256"])).val()
    boxed = cq.importers.importStep(str(CAD / "Custom/Z_NEMA23_Leadscrew_Motor_Mount_M3-2.step")).val()
    intersects = False
    for corner in ("FL", "FR", "RL", "RR"):
        screw = parts["leadscrew_" + corner]
        front = corner.startswith("F")
        original = parts["zmount_" + corner]
        control = on_axis(boxed, screw, front)
        if abs(original.Volume() - common_volume(original, control)) > 0.03:
            raise ValueError(f"Boxed mount does not reproduce released placement at {corner}")
        rail_name = "cbeam_Yflat_1" if corner.endswith("L") else "cbeam_Yflat_11"
        rail = parts[rail_name]
        boxed_volume = common_volume(original, rail)
        r2_volume = common_volume(on_axis(r2, screw, front), rail)
        print(f"{corner} / {rail_name}  boxed {boxed_volume:.3f} mm³  R2 {r2_volume:.3f} mm³")
        intersects |= max(r2_volume, boxed_volume) > 0.001
    return 2 if intersects else 0


if __name__ == "__main__":
    raise SystemExit(main())
