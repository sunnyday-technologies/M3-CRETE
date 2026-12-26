# M3-CRETE firmware — development reference, commissioning on hold

> **Z commissioning remains ON HOLD under the November 29, 2026
> [design-status update](https://github.com/sunnyday-technologies/M3-CRETE/commit/8fd1cc614f9e6c5746fef97081c7526c776ed25a).**
> A qualified controls reviewer must reconcile the hardware, installed firmware
> and commissioning plan before Z motion or homing commissioning. See the
> [required review record](../docs/z-commissioning-hold.md).

This directory sketches a full-machine Klipper configuration. It is **not an
install target or a validated machine configuration**. The separate
[M3-CRETE-FIRMWARE repository](https://github.com/sunnyday-technologies/M3-CRETE-FIRMWARE)
contains staged development artifacts; its Stage 1 Z commissioning is also on
hold. Repository contents do not establish what is installed on the machine.

Earlier install, jog, current/threshold tuning, homing, printing, E-stop enable
and resonance-calibration instructions are withdrawn from this README. Do not
copy this directory to the Pi or run the other repository's installer as part
of this review. No configuration or installer has been changed or disabled;
these documentation changes are not a software interlock.

## What's in this directory

These files are inputs for controls review, not approved operational settings.

| File | Reference content |
|---|---|
| `printer.cfg` | Entry point and include graph |
| `mcu.cfg` | Placeholder MCU connection |
| `kinematics.cfg` | Cartesian kinematics and unvalidated motion limits |
| `steppers.cfg` | X, dual-Y, four Z drives and nozzle-valve stepper; endstops and coordinate limits |
| `tmc.cfg` | Assumed driver configuration, sense resistors, currents and StallGuard thresholds |
| `homing.cfg` | Proposed bottom-Z-first sequence and subsequent X/Y moves; no sequence is approved |
| `cooling.cfg` | Cooling reference with hardware-dependent placeholders |
| `z_tilt.cfg` | Incomplete tramming/probe reference with unsupported historical comments |
| `macros.cfg` | Print, cancel and driver-readout macros; not approved for use |
| `estop.cfg` | Optional software monitoring/power-control reference; not a validated protective function |
| `input_shaper.cfg` | Optional motion-based resonance reference; not commissioned |
| `moonraker.conf` | Service/update integration reference |

## Hardware and axis conventions for review

The source assumes a BTT Kraken V1.0, Raspberry Pi 5/Klipper host, seven
NEMA23 motion motors, GT2 belt drives on X/Y and four Tr8×2 Z lead screws.
The nozzle-valve stepper and material pump are separate functions. Historical
hardware descriptions differ between artifacts; the reviewer must identify the
actual board revision, drivers, motors, sense resistors and installed mapping.
A generic board name or previously reported Stage 1 operation is not current
controls acceptance.

The slot and pin declarations are retained in `steppers.cfg` and `tmc.cfg` for
inspection. Their cited upstream reference is BIGTREETECH's
[`generic-bigtreetech-kraken.cfg`](https://github.com/bigtreetech/BIGTREETECH-Kraken/blob/4a3303f/Firmware/generic-bigtreetech-kraken.cfg).
Match the actual board and supported Klipper driver declaration before any
later approved configuration change; this README does not approve electrical
values or direct jumper/wiring changes.

| Reference role | Source allocation / convention | Evidence still required |
|---|---|---|
| Z0 / Z1 / Z2 / Z3 | S1–S4; front-left / front-right / rear-left / rear-right | Physical corner mapping, direction, individual sensing and coordinated stop behavior |
| X | S5; positive toward the right when viewed from the front | Installed travel, direction, sensing and clearance |
| Y / Y1 | S6/S7; positive toward the rear | Dual-drive alignment, sensing and fault behavior |
| Nozzle valve | S8 | Mechanism, control behavior and separate process review |

The front-left orientation and Z-up convention are design references. The
installed coordinate datum, nozzle offset and bounds remain review items.

## Bottom homing does not establish coplanarity

**Bottom Z homing remains the design intent, with no preliminary trip to the
top.** In the intended StallGuard-assisted Z leveling sequence, motor-load sensing identifies each corner reaching its bottom stop. The four aligned stops define the machine reference plane. The [separate Stage 1 reference](https://github.com/sunnyday-technologies/M3-CRETE-FIRMWARE/tree/1df6d978152fc2101e054c47b66506864dcf3364) has placeholder X/Y axes. Adequacy at
all four installed corners is unverified, and a separate or more sensitive
homing probe may be needed.

Klipper permits each additional Z stepper to home to its own configured
endstop ([multi-stepper semantics](https://www.klipper3d.org/Config_Reference.html#stepper_z1)).
That capability does not measure corner height: independent load-triggered
stops do not prove a common plane, alignment to the print surface or repeatable
Z referencing. Coplanarity requires independently measured geometry and a
defined tolerance. Klipper also documents
[Z sensorless-homing accuracy and load/current/temperature/speed limitations](https://www.klipper3d.org/TMC_Drivers.html#limitations).

The existing `homing.cfg` proposes Z motion followed by a clearance move and
X/Y homing. Its ordering and clearance are unapproved. Neither a completed
homing command nor its console output proves that subsequent motion is clear.
The shared [review requirements](../docs/z-commissioning-hold.md) cover the
entire sequence and what happens when individual corners stop at different
times or fail to stop.

Historical coplanarity claims in `steppers.cfg`, `homing.cfg` and `z_tilt.cfg`
are superseded by this hold. `z_tilt.cfg` contains a `[z_tilt]` reference but
does not establish an implemented probe arrangement; it is not a validated
tramming capability. A global coordinate offset does not independently
correct corner alignment. These configuration files remain unchanged pending
a separate controls-owned review and patch.

## Nominal envelope, usable travel and ground mapping

| Item | Status |
|---|---|
| Default M3-2 nominal envelope | X 2000 × Y 1000 × Z 1000 mm, a design target |
| M3-1 nominal envelope | X 1000 × Y 1000 × Z 1000 mm, a design target |
| Installed usable travel | Unmeasured/unapproved in this reference, on every axis |
| Historical CAD Z stroke | 728.87 mm recorded in the source comments; not installed-machine travel evidence |
| Existing Z configuration | `position_endstop: 0`, `position_min: 0`, `position_max: 718`; placeholder datum and unapproved limit, unchanged |

Nominal dimensions are neither firmware limits nor verified working volume.
The CAD stroke, coordinate bounds, toolhead offset and actual clearances must
be reconciled before usable travel can be approved. No limit adjustment or
motion test is authorized here.

Future ground-height mapping would measure an XY grid of the print surface
while retaining a fixed machine Z home datum. It is separate from both homing
and gantry tramming. A rugged printhead supplies no height measurement; do not
use the nozzle as a ground-contact probe.

## Qualified review and remaining scope

Use the [shared controls review requirements](../docs/z-commissioning-hold.md)
to record installed hardware/software identity, datum and geometry, sensing
repeatability at all four corners, coordinated stopping and fault behavior,
usable travel/clearances, protective functions and commissioning authority.
Any motion needed to collect evidence requires a separately authorized future
test plan. “Klipper: Ready” is not a release decision.

`estop.cfg` is only a software reference. Its presence does not verify a
hardware stop, power-removal behavior, power-off holding or restart prevention.
Qualified controls/electrical and mechanical/safety review must address the
actual installation under the [public electrical scope boundary](../ELECTRICAL_SCOPE_BOUNDARY.md).
No enable/test recipe is supplied here.

Cooling, temperature placeholders, nozzle-valve calibration and input shaping
remain unvalidated. Material pumping is a separate related project; the
reference MAI 2PUMP Pictor does not establish an implemented pump interface,
pressure advance or permission to print.

**Owner and applicable qualified professional review are required. Reviewing
or merging documentation does not lift the hold.** Any subsequent commissioning
authorization must identify its reviewed configuration, test plan, evidence and
scope separately.

## Contributing

This reference is part of [M3-CRETE](https://github.com/sunnyday-technologies/M3-CRETE),
licensed under CERN-OHL-W-2.0. Submit documentation and controls findings for
review; do not treat a source edit as commissioning acceptance.
