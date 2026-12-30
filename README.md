# M3-CRETE — Experimental Open-Hardware Concrete/Paste Printing Reference

**A meter-scale cartesian motion reference for qualified technical teams working
with cementitious material extrusion in controlled R&D, laboratory, or
supervised institutional settings.**

M3-CRETE is an experimental open-hardware reference design, not a consumer
product, hobby kit, finished machine, certified construction printer, or
structural concrete production system.

> **Z commissioning is ON HOLD.** The November 29, 2026
> [design-status update](https://github.com/sunnyday-technologies/M3-CRETE/commit/8fd1cc614f9e6c5746fef97081c7526c776ed25a)
> retains bottom homing as design intent, with no preliminary trip to the top.
> A qualified controls reviewer must reconcile the installed hardware, firmware
> and commissioning plan before Z motion or homing commissioning. Independent
> StallGuard stops do not establish coplanarity. See the
> [review requirements and evidence limits](docs/z-commissioning-hold.md).
> Documentation changes do not enable motion or release the hold.

Read first:

- [Safety Notice](SAFETY_NOTICE.md)
- [Electrical Scope Boundary](ELECTRICAL_SCOPE_BOUNDARY.md)
- [Disclaimer](DISCLAIMER.md)

The public release is limited to mechanical design information, low-voltage
control-interface references, and software/firmware references where published.
It does not include AC mains wiring instructions, control-panel build
instructions, facility-connection instructions, safety-rated emergency-stop
circuit designs, 48 V high-current distribution design, or code-compliance
instructions.

**M³** = **M**obile · **M**odular · **M**eter³

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19647435.svg)](https://doi.org/10.5281/zenodo.19647435)

Developed by [Sunnyday Technologies](https://sunn3d.com).

## Full-bed cable-chain motion study

[![R3 cable chains following the simulated coverage print](CAD/reviews/r3-335-full-bed/full-bed-poster.jpg)](https://m3-crete.com/motion-study/)

[Rotate the 434-component R3 assembly](https://m3-crete.com/motion-study/?view=model) · [Watch the simulated full-bed print](https://m3-crete.com/motion-study/#demo) · [Download the CAD and guide 3MFs](CAD/reviews/r3-335-full-bed/README.md)

## M3-2 with the M3-CRETE Printhead

[![M3-2 review assembly with the front-mounted printhead and a close-up of its exterior](CAD/reviews/printhead/assembly-preview.png)](CAD/reviews/printhead/README.md)

[Download the full STEP](https://media.githubusercontent.com/media/sunnyday-technologies/M3-CRETE/main/CAD/reviews/printhead/M3-2_Printhead_Exterior_Review.step) · [Rotate the model](https://m3-crete.com/printhead/?view=assembly) · [Standalone printhead](https://github.com/sunnyday-technologies/M3-CRETE-Printhead)

The 384-component review includes the front-mounted printhead and a cable-chain bridge seated on both X-carriage plates. Separate lands guide the extruder and X-motor leads. [Inspect the bridge in 3D](https://m3-crete.com/printhead/?view=bridge). See the [clearance results and measurement assumptions](CAD/reviews/printhead/README.md).

## October reference CAD — 2026-10-22

The [full M3-2 STEP](https://media.githubusercontent.com/media/sunnyday-technologies/M3-CRETE/main/CAD/M3-2_Assembly.step)
retains 158 occurrences and 32 V-wheels, with eight wheels on the dual-plate
X carriage. The owner-approved reference placement and bounded software checks
are documented in the [placement review](CAD/X_CARRIAGE_REFERENCE_PLACEMENT.md).
See the [assembly ISO](CAD/renders/reference_full_assembly_iso.png) and
[ghosted lead-screw view](CAD/renders/reference_leadscrew_ghosted_iso.png).

The full STEP and renders show four older boxed Z mounts. BOM item 24 calls for four mounts and links the standalone [R2 STEP](CAD/Custom/Z_NEMA23_Leadscrew_Motor_Mount_Open_Access_2026-10-22_R2.step) and [matching STL](CAD/Custom/Z_NEMA23_Leadscrew_Motor_Mount_Open_Access_2026-10-22_R2.stl). R2 retains the original authored mounting tab. Its interface with the released frame requires review. See the [mount revisions](CAD/Z_MOTOR_MOUNT_REVISIONS.md) and the [74-entry BOM v2.20.0](https://bom.m3-crete.com/bom/).

**StallGuard-assisted Z leveling.** The four aligned bottom stops define the intended reference plane. Each Z drive uses StallGuard motor-load sensing to detect when its corner reaches its stop. This references the gantry to the machine stops. Stop alignment, repeatable detection at all four corners and gantry alignment require independent measurement. Bed probing and ground-height mapping are separate. [Z commissioning remains on hold](docs/z-commissioning-hold.md).

A [separate full assembly with the frame-fit C mount](CAD/reviews/2026-12-C/README.md) is available for design review. Its four mounts passed static clearance checks at the released pose.

See the [M3-2 design and build status](docs/m3-2-design-status.md) for the outstanding interfaces and the evidence needed for a particular build.

| Spec | Value |
|------|-------|
| **Open BOM component target** | Under $5,000 for public mechanical/low-voltage reference components where current commodity pricing and substitutions allow; professional electrical/power-control scope is excluded |
| **Nominal design envelope** | Default M3-2 target: X 2000 × Y 1000 × Z 1000 mm. This is not measured travel or a verified working volume. |
| **Usable travel** | Requires measurement, defined coordinate offsets, clearances and reviewed limits on the installed machine. External footprint and shipping configuration are also unverified here. |
| **Printhead weight target** | ~1.5 kg |
| **License** | CERN-OHL-W-2.0 |

---

## Why M3-CRETE

Most concrete 3D printers are either proprietary industrial systems or one-off
research machines tied to specific institutions. M3-CRETE targets the space
between: an open mechanical and controls reference that qualified teams can
study, adapt, and validate within their own controlled research or development
programs.

### Target Applications

- Non-structural research specimens
- Process-development articles
- Digital formwork, molds, and fixtures
- Controlled materials and toolpath studies
- Laboratory and supervised institutional demonstrations
- Non-structural prototype objects where separately reviewed

Printed outputs require separate physical validation. No printed output from an
M3-CRETE-derived system may be used for structural, load-bearing, life-safety,
building-code, transportation, water-control, pressure-containing, occupied,
public-access, or permanent construction use unless separately designed, tested,
permitted, and approved by the responsible licensed professionals and
authorities for that specific project.

---

## Design Principles

### Mechanical Rigidity, Serviceability

The frame is engineered closer to CNC machine standards than desktop 3D
printers: rigid, durable, and precise. Mechanical components use standard
aluminum extrusions and commodity hardware where practical, so qualified teams
can inspect, replace, and modify parts without single-source dependency.

### Lower Moving Mass, Still Hazardous

The current drive system is sized for the reference geometry using project
calculations and component assumptions that still require physical commissioning
and load validation. This does not make the machine safety-rated or safe for
unsupervised use. Moving axes, pinch/crush hazards, cementitious materials,
pressurized hoses, electrical systems, and software-controlled motion all
require qualified review, guarding, PPE, training, and operating procedures.

### No Thermoplastic Melt System

Cementitious materials harden through hydration rather than thermoplastic melting and cooling, so the reference design does not use an FDM-style heated bed, hot end, or part-cooling system. That removes one class of hardware, but this repository does not establish a quantified cost, energy, or reliability advantage over other printer architectures.

### Designed for Research Iteration

Some non-structural components such as brackets, guides, and enclosure parts are
designed to be 3D-printable. Those printed parts still require inspection,
material selection, and project-specific validation before use in a working
machine.

---

## Firmware and Software Compatibility

M3-CRETE runs on established open-source toolchains. No proprietary software required.

| Layer | Compatible Tools |
|-------|-----------------|
| **Firmware** | Marlin, Klipper |
| **Slicers** | Cura, OrcaSlicer, PrusaSlicer |
| **Controls** | Standard stepper drivers, common control boards |
| **CAD/CAM** | Any tool that exports STL, OBJ, or 3MF |

Standard G-code workflows provide full, transparent control over toolpaths, layer heights, and extrusion parameters.

Development firmware artifacts are maintained in
[M3-CRETE-FIRMWARE](https://github.com/sunnyday-technologies/M3-CRETE-FIRMWARE).
Its Stage 1 Z commissioning is on hold. The [full-machine reference](firmware/README.md)
and the staged firmware are inputs for qualified review, not approved install
targets. The [commissioning hold](docs/z-commissioning-hold.md) applies to both.
Neither repository snapshot proves the deployed configuration; existing macros
and installers remain unchanged and can affect hardware if used.

---

## Repository Structure

```
M3-CRETE/
├── CAD/
│   ├── M3-2_Assembly.step       # Development STEP assembly snapshot via LFS
│   ├── m3_2_assembly.py         # CadQuery assembly generator (source of truth)
│   ├── self_check.py            # 5-gate automated validation harness
│   ├── kinematics_eval.py       # Structural analysis (deflection, torque, belts)
│   ├── Custom/                  # 3D-printable brackets (STEP + STL)
│   ├── Components/              # OpenBuilds parts library (CC BY-SA 4.0)
│   └── Advanced/                # Extended parts (C-beam, joining plates)
├── bom/
│   ├── data.json                # BOM source of truth (v2.7.0; 65 reference entries)
│   └── index.html               # Interactive BOM viewer (bom.m3-crete.com/bom)
├── firmware/                    # Reference Klipper config (machine config: M3-CRETE-FIRMWARE)
├── blog/                        # Build logs and project updates
└── config.js                    # Model variants (M3-1, M3-2)
```

### AI-Assisted CAD Workflow

This project uses [CADCLAW](https://github.com/sunnyday-technologies/CADCLAW), an automated checking framework for STEP CAD developed during this project. A declarative assembly spec places authored STEP parts by connector frames and datum chains, while software checks inspect selected inventory, interference, adjacency, dimensional, orientation, and floating-part rules. CADCLAW places parts authored in native CAD; it does not generate geometry. These checks are bounded software evidence, not proof of manufacturability, structural performance, tolerance compliance, safety, or physical fit.

See the [CADCLAW repo](https://github.com/sunnyday-technologies/CADCLAW) for the generalized, reusable framework.

---

## Material Compatibility

M3-CRETE is a hardware reference, not a materials approval. It does not
prescribe a construction mix, validate printed outputs, or certify any
cementitious formulation for field use. Mixes, toolpaths, curing, durability,
and acceptance criteria require separate physical testing and professional
review for each use case.

For early-stage materials-evidence and mix-design decision support, see
[CEMFORGE](https://cemforge.ai/concrete-printers/). Where sufficient source
evidence exists, it can help organize candidate formulations for review; it does
not establish a mix's performance or fitness. Every candidate requires physical
testing, provenance review, and qualified approval before project use.

---

## Project Status

M3-CRETE is in active development. Current focus areas:

- Finalizing the open BOM and build documentation
- Validating open assembly notes and build sequence
- Establishing firmware profiles for concrete-specific extrusion parameters

Interested in contributing design feedback, supplier corrections, or controlled
build notes?
Open an issue or start a GitHub discussion.

---

## Disclaimer

M3-CRETE is provided as-is for experimental, educational, and development
purposes. Concrete/paste printing involves moving machinery, cementitious
materials, pressurized material handling, and electrical systems that pose real
safety risks. Users assume all responsibility for safe design, construction,
commissioning, guarding, training, inspection, and operation of any system built
from these files.

### Electrical / AC Mains Boundary

Any AC mains wiring, control-box integration, grounding, bonding, overcurrent
protection, disconnects, emergency-stop power circuits, facility connection,
inspection, or code compliance work must be performed by qualified personnel, a
licensed electrician where required, or a qualified control-panel shop.

The public M3-CRETE files may identify electrical interfaces, low-voltage
controls, and component references, but they are not AC mains wiring
instructions, control-panel build instructions, or a substitute for applicable
electrical codes, authority-having-jurisdiction review, or professional
electrical judgment.

See [SAFETY_NOTICE.md](SAFETY_NOTICE.md),
[ELECTRICAL_SCOPE_BOUNDARY.md](ELECTRICAL_SCOPE_BOUNDARY.md), and
[DISCLAIMER.md](DISCLAIMER.md) for full details.

---

## License

This project is licensed under the **CERN Open Hardware Licence Version 2 — Weakly Reciprocal** ([CERN-OHL-W-2.0](https://ohwr.org/cern_ohl_w_v2.txt)).

You may use, modify, and distribute this design under the terms of that license. Modifications to covered files must be made available under the same license. This project includes no warranty of any kind.

**Dual License Notice:** V-Slot component CAD models in `CAD/Components/` are based on [OpenBuilds](https://openbuilds.com) designs and are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). All other project files (custom parts, BOM viewer, firmware configs, documentation) are licensed under CERN-OHL-W-2.0.

See [LICENSES/](LICENSES/) for full license texts.

---

## Related Projects and Resources

| Resource | Description |
|----------|-------------|
| [Convergence Engineering whitepaper](https://doi.org/10.5281/zenodo.19863080) | Methodology paper that uses M3-CRETE as a public case study; introduces the *time to silence* metric. CC BY 4.0 preprint, Zenodo. |
| [Sunnyday Technologies](https://sunn3d.com) | Parent company — concrete 3D printing and engineered cementitious composites |
| [M3-CRETE Project Page](https://sunn3d.com/m3-crete/) | Hosted project overview and Sunnyday contact path |
| [CADCLAW](https://github.com/sunnyday-technologies/CADCLAW) | Automated STEP assembly compilation and validation, extracted from this project |
| [CEMFORGE™](https://cemforge.ai/concrete-printers/) | AI-powered concrete formulation platform by Sunnyday Technologies |
| [M3-CRETE Firmware](https://github.com/sunnyday-technologies/M3-CRETE-FIRMWARE) | Firmware configurations for Klipper |

---

## Author

**Nicholas Sonnentag** ([ORCID 0009-0002-1897-384X](https://orcid.org/0009-0002-1897-384X)) — mechanical engineer, founder of [Sunnyday Technologies](https://sunn3d.com). M3-CRETE is designed and maintained by Nick; CAD iteration is LLM-assisted but the engineering judgment, component selection, build decisions, and direction are his.

- LinkedIn: [Nicholas Sonnentag](https://www.linkedin.com/in/nicholas-sonnentag)
- Email: `info@sunn3d.com`

## Citation

If you use M3-CRETE designs in research, a controlled build, or derivative
work, please cite:

```
Sonnentag, N. (2026). M3-CRETE: Open-Source Concrete 3D Printer.
Sunnyday Technologies.
https://doi.org/10.5281/zenodo.19647435
```

For the methodology paper that uses M3-CRETE as a public case study, cite:

```
Sonnentag, N. (2026). Convergence Engineering: Commissioning Autonomous
Software by Measuring the Rate at Which Novel Failures Trend Toward Zero.
Sunnyday Technologies. https://doi.org/10.5281/zenodo.19863080
```

A [`CITATION.cff`](CITATION.cff) file is included for automated citation tooling.

## Contributing

We welcome issues, pull requests, and design feedback from qualified teams. If
you are working with cementitious extrusion in a controlled technical setting,
your experience is valuable — open an issue or start a
[discussion](https://github.com/sunnyday-technologies/M3-CRETE/discussions).

**Contact:** info@sunn3d.com
