# M3-2 with the frame-fit Z mount, candidate C

This separate design-review assembly places the selected open motor mount at each of the four Z posts of the October 22 reference frame. The October assembly remains available with its boxed mounts. SN 001's printed open mount corresponds to the earlier owner-supplied STL. Its X motor uses the outer X-carriage gantry plate, BOM item 84. The physical build and candidate C have separate revision histories.

| Download | Contents |
|---|---|
| [Full candidate STEP](https://media.githubusercontent.com/media/sunnyday-technologies/M3-CRETE/main/CAD/reviews/2026-12-C/M3-2_Full_Assembly_C_Local_Review.step) | 158 occurrences including 32 V-wheels and all four C mounts. |
| [Four-corner interface STEP](https://media.githubusercontent.com/media/sunnyday-technologies/M3-CRETE/main/CAD/reviews/2026-12-C/M3-2_Four_Corner_Interface_Review.step) | The four mounts and their modeled neighbors, in machine coordinates. |
| [Mount STEP](M3-2_Open_R2_Frame_Fit_Candidate_01.step) · [Mount STL](M3-2_Open_R2_Frame_Fit_Candidate_01.stl) | C retains the open R2 body above the floor and the frame-compatible tab below it. |

## What was checked

The three CAD exports were reopened. Each mount was screened against the other 157 occurrences in the saved pose. At each corner, ten nearby components received exact solid-intersection checks. All 40 pairs had zero common volume. Six 3 mm diameter witnesses at each corner cleared the tab and the modeled rail end. These 24 checks establish hole-centre registration. The full-model comparison preserved the geometry of the other 154 occurrences. The STL check found closed, consistently oriented edges and a volume difference of about 0.003% from the STEP.

The original standalone R2 tab intersected the modeled upper Y member at each corner. C addresses that specific interface. The X motor/plate overlap, rigid wheel/rail overlap and combined-axis clearances remain open. Installed fit, fastener engagement, load retention, repeatability and measured travel need machine-specific evidence. Z commissioning remains on hold. [Design and build status](../../../docs/m3-2-design-status.md) · [Commissioning hold](../../../docs/z-commissioning-hold.md)

## Reproduce the CAD checks

Use a disposable checkout with Git LFS payloads present and the Python CAD environment (CadQuery, NumPy and SciPy). Run `build_check.py`, `check_export_mesh.py` and then `full_assembly.py` in that order. The generators write fresh exports and check records next to the scripts. STEP export timestamps may change the file hashes on replay. The published records identify the tested files. Mechanical/product-safety and controls review applies before fabrication or commissioning.

[Corner checks and source hashes](verification.json) · [Full-assembly comparison](full-assembly-check.json) · [Mesh verification](mesh-check.json)
