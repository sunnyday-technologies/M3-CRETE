# M3-2 design and build status

December 26, 2026 · Z commissioning is **on hold**. This review covers the October 22 reference and distinguishes the published design from an installed machine. [Commissioning hold and review authority](z-commissioning-hold.md)

## Builder questions raised by Redstick

Redstick’s December 23 documentation review identified four responsibilities for a team starting from the public files. The team sources the parts, assembles the motion system, develops a mix for its feed equipment and commissions the installed machine. Redstick assessed the published material. The CAD measurements below come from our engineering review. [Redstick review RS-R3862](https://www.redstick.io/reviews/m3-crete)

- **Sourcing.** Select the model in the BOM viewer, review supplier options and export a buy list. Verify stock, dimensions and delivered price for the actual build. [Interactive BOM](https://bom.m3-crete.com/bom/)
- **Assembly.** The October STEP and the separate candidate C are both available. C addresses the upper Z-mount tab at each corner. The X motor interface and wheel contacts still require review. [Candidate C and its checked interfaces](../CAD/reviews/2026-12-C/README.md)
- **Mix.** The motion-system BOM supplies no print mix. The free LOGiMIX binder comparison is a starting point for choosing trial materials. Pumpability, extrusion and shape retention depend on the local supply and physical trials. [Binder comparison](https://logimix.io/examples/idaho-falls-farmstead/)
- **Commissioning.** StallGuard-assisted leveling is designed to reference each Z corner to an aligned bottom stop. The stop heights define the intended gantry plane. A qualified controls reviewer must reconcile the installed machine, firmware and test evidence before Z commissioning. [Commissioning hold](z-commissioning-hold.md)

## What the files represent

| Reference | What a builder can rely on |
|---|---|
| Full STEP and assembly renders | 158 modeled occurrences, 32 V-wheels, eight wheels on the dual-plate X carriage, four boxed Z mounts. The screw models are smooth envelopes. [Assembly and release identity](../CAD/README.md) |
| BOM v2.20.0 | 74 entries. Item 24 lists four mounts with matching standalone R2 STEP/STL. Their authored tab differs from the boxed assembly mount. Item 67 lists seventeen modeled 1 m lengths of 4080 C-Beam plus one procurement spare. Two moving Y rails carry the two-segment X gantry. [Parts and component revision](../CAD/Z_MOTOR_MOUNT_REVISIONS.md) |
| Z reference | StallGuard-assisted Z leveling is designed to detect each corner reaching an aligned bottom stop from motor load. Stop heights define the intended machine plane. Repeatability at each corner, the resulting gantry alignment, level relative to gravity and bed or ground height are distinct measurements. [Design intent and review requirements](z-commissioning-hold.md) |
| Envelope and travel | 2000 × 1000 × 1000 mm is nominal. The released pose yields 211.381 mm down and 517.494 mm up in the CAD Z-stroke calculation (728.875 mm total). Combined-axis clearance is a separate question. The full-machine development configuration contains maxima of 2000/1000/718 mm. The Stage 1 reference at `1df6d97` has placeholder X/Y axes. Installed configuration, usable travel and datum require machine-specific evidence. [Firmware references](../firmware/README.md) |

## Interfaces that affect assembly

- **Z mount to frame.** With the motor axis, floor height and front/rear orientation held to the release, R2 intersects the top Y member by 3,359.269 mm³ at each of the four posts. The corresponding boxed mount has zero detected common volume with that member. The boxed part includes a 13 mm tab shift and revised tab holes. The R2 trial preserves the standalone part as supplied. A shared outer size or motor hole pattern cannot establish frame fit. [Four-corner replay](../CAD/check_mount_interfaces.py) · [Boxed mount derivation](../CAD/derive_z_motor_mount.py)
- **X motor and plate.** At the saved pose, `motor_74` and `plate_85` intersect by 449.265 mm³ across the pilot and shaft regions. The modeled shaft is 6.35 mm here, while the purchasing reference specifies 8 mm. The diagnostic stepped plate clears the modeled motor by 0.300 mm, but leaves only 1.848 mm of the 3 mm plate at an affected bore. Installed motor dimensions, bolt load path, edge support, pulley registration and fastener access need a disposition before releasing a revised plate. [X-carriage reference](../CAD/X_CARRIAGE_REFERENCE_PLACEMENT.md)
- **Wheels and motion.** All 32 rigid wheel profiles intersect their assigned rails at the saved pose (71.340–390.866 mm³). All 168 longitudinal wheel samples also showed intersection. Actual wheel material, eccentric adjustment, preload and rolling behavior require separate evidence. The 123-pose study found beam/motor collisions at high Y and X-motor/top-frame collisions at coupled high Y and Z. Smaller diagnostic bounds still contain other overlaps. Neither study establishes operational limits.
- **Sourcing and hardware.** The structural CSV counts modeled bodies. The hardware CSV estimates fasteners from proximity and other rules. Three X splices use internal bars and centered 2040 inserts. Joint counts, wheel spacers, purchased profiles and supplier substitutions should be reconciled with a specific build before ordering. [Purchasing BOM](../bom/data.json) · [Hardware pack and verification notes](../bom/m3-2-final-hardware-pack.json)

## Existing lab printer and a build from public files

| Question | Existing lab machine | Team starting with the public files |
|---|---|---|
| What is assembled? | Start with the installed revision and existing photos, measurements and build records. Previously reported SN 001 dimensions include a 6 mm post-to-frame spacer and about 1 mm carriage-to-post gap. The owner identified the earlier open print file for the Z mount and the outer gantry plate, BOM item 84, for the X motor. Compare actual tabs, pilot and shaft clearances and wheel contact where the STEP differs. | Select a model, reconcile its purchasing quantities with the released assembly and choose a reviewed mount/frame interface. Verify substitutes, fabrication drawings, fastener stacks and clearances before treating the package as an assembly plan. |
| What remains for motion review? | Match existing evidence to the installed equipment. Distinguish energized holding, power-loss retention, per-corner stop detection, repeatability, tramming and loaded toolhead clearance. A missing public record leaves the state of that unit unknown. | Establish the installed configuration and datum for the new build, document the sensing and protection review and obtain machine-specific authorization under the hold. Packaging the files supplies no commissioning record. |
| What remains for material trials? | Identify the actual pump, hose, nozzle, material source and any prior trial results for that lab setup. | Source materials and a compatible feed system separately. Binder comparisons can inform trial selection. Pumpability, extrudability and shape retention need physical evidence for the selected material and equipment. |

Review of these public build and BOM changes requires the owner and applicable mechanical and controls professionals. Any future commissioning authorization is a separate decision under the existing hold.
