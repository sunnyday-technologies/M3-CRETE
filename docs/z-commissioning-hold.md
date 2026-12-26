# Z commissioning hold — controls review requirements

**Status: ON HOLD.** This document carries forward the November 29, 2026
[design-status update](https://github.com/sunnyday-technologies/M3-CRETE/commit/8fd1cc614f9e6c5746fef97081c7526c776ed25a)
and the [build-guide hold](../build-guide/index.html#z-homing-hold).
A qualified controls reviewer must reconcile the installed hardware, firmware
and commissioning plan before Z motion or homing commissioning.

These are documentation and review requirements, not a commissioning procedure.
Do not use these documents to install a machine configuration, enable motor
power, set motor current or direction, tune stall detection, jog, home, tram,
calibrate motion or print. No configuration, macro, installer or protective
function is changed by this documentation reconciliation. The hold is not a
software interlock; existing files can still command motion if used.

## Design intent and evidence limits

The M3-2 design retains **bottom Z homing**, with no preliminary trip to the
top. **StallGuard-assisted Z leveling** references the gantry to the machine stops by design. The four aligned bottom stops define the intended reference plane. Each Z drive uses StallGuard motor-load sensing to detect when its corner reaches its stop.
Whether it has adequate sensitivity and repeatability on the installed machine
is unresolved; the reviewer must determine whether a separate or more sensitive
homing probe is needed. A reference BOM without switches is not evidence that
additional sensing is unnecessary.

| Quantity | Meaning and current status |
|---|---|
| M3-2 nominal envelope (default) | X 2000 × Y 1000 × Z 1000 mm: a design target, not measured travel, a working volume or the external footprint. |
| M3-1 nominal envelope | X 1000 × Y 1000 × Z 1000 mm: also a design target. |
| Usable travel | Not established here. It requires installed-machine measurements, a defined coordinate datum, toolhead and obstacle clearances, and reviewed margins on every axis. |
| Historical CAD Z stroke | 728.87 mm, as recorded in the reference configuration comments and associated with `CAD/z_travel.py`; model-derived evidence, not a new measurement or an installed-machine acceptance result. |
| Existing firmware Z limit | Both repositories currently contain `position_max: 718` with `position_endstop: 0` and `position_min: 0`. These are unapproved configuration values with a placeholder datum, not a verified 718 mm working stroke. |

The configuration evidence above is at M3-CRETE
[`8fd1cc6`](https://github.com/sunnyday-technologies/M3-CRETE/blob/8fd1cc614f9e6c5746fef97081c7526c776ed25a/firmware/steppers.cfg)
and M3-CRETE-FIRMWARE
[`1df6d97`](https://github.com/sunnyday-technologies/M3-CRETE-FIRMWARE/blob/1df6d978152fc2101e054c47b66506864dcf3364/klipper/printer.cfg).
Neither repository snapshot proves what is installed. Do not transfer nominal
dimensions or historical CAD numbers into firmware limits. The reviewer must
reconcile stroke, coordinate limits, offsets and clearances for the actual build.

## Homing, tramming and ground mapping are separate

- **Homing** establishes a machine coordinate reference using a reviewed
  sensing arrangement and datum.
- **Coplanarity** means the measured reference points lie in a common plane
  within a specified tolerance. **Tramming** aligns the gantry to a defined
  reference plane; being level relative to gravity is a separate condition.
- **Ground-height mapping** would measure the print surface on an XY grid for
  later height compensation while retaining the fixed machine Z datum. It is a
  future capability, not an implemented or validated feature. A rugged
  printhead does not measure height. Do not use the nozzle as a ground-contact
  probe.

Klipper supports an additional Z motor stopping on its own configured endstop;
without its own endstop it follows the primary axis endstop
([multi-stepper reference](https://www.klipper3d.org/Config_Reference.html#stepper_z1)).
**Independent StallGuard stops do not establish coplanarity.** They report
motor-load thresholds, not corner heights. Stop geometry, deformation, corner
offsets and repeatability must be measured against a defined datum. Four stop
events, a successful homing command, or a macro's success message cannot supply
that evidence.

Klipper documents limitations in Z sensorless-homing accuracy and dependence on
load, current, temperature and speed
([sensorless-homing limitations](https://www.klipper3d.org/TMC_Drivers.html#limitations)).
Its [Z tilt feature](https://www.klipper3d.org/Config_Reference.html#z_tilt) uses
probed points. The presence of a `z_tilt.cfg` reference is not evidence of an
installed probe, validated tramming or a ground-height map.

## Required qualified review record

Every item below needs a named responsible reviewer, evidence for the actual
machine and a recorded disposition. No completed acceptance record is supplied
by this documentation patch. Any measurements requiring motion belong to a
separately authorized future test plan, not work permitted during this hold.

| Review area | Required evidence and decision |
|---|---|
| Installed hardware | Board revision, actual driver hardware and compatible Klipper driver declaration, current-sense values, motor and lead-screw specifications, driver-to-corner mapping, DIAG/endstop routing, and the installed stop/sensor arrangement. Resolve conflicting historical hardware descriptions against the actual build. |
| Installed software | Host/MCU Klipper revisions, deployed configuration and full include graph, differences from both repository snapshots, and every relevant startup, homing, jog, force-move, print, stop and restart path. Record installer/update behavior and placeholder axes; a parsing success or “Ready” state is not acceptance. |
| Datum and geometry | Physical stop condition and positions, independently measured corner geometry, frame/gantry deformation, toolhead offset and chosen Z reference; define coplanarity, alignment and repeatability tolerances and the measurement method. |
| Sensing at all four Z corners | An approved future method and acceptance criteria for sensitivity, repeatability, load/current/temperature/speed dependence, false or missed triggers, and a decision on any additional homing sensor. No threshold or current is approved here. |
| Coordinated motion and faults | Actual per-corner stop semantics and macro sequence; behavior when one corner stops early or fails to stop, allowable skew/racking and forces, communication/sensor faults, power loss, loss of holding torque and recovery. A lead screw's resistance to back-driving is not verified power-off holding. |
| Usable travel and clearances | Measured bounds on each axis, stop and toolhead clearance, obstacles, reviewed margins, coordinate offsets and resulting firmware limits; reconcile any CAD result with the installed machine. No nominal envelope value is a commissioning limit. |
| Protective functions and access | Qualified controls/electrical and mechanical/safety owners must define and verify guarding, exclusion/access arrangements, protective stop and E-stop behavior, power-loss response, reset/restart prevention and recovery for the actual installation. Software macros and StallGuard are not evidence of an accepted protective system. |
| Commissioning authority | A versioned test plan with prerequisites, quantitative acceptance and abort criteria, evidence capture, unresolved findings and responsible owners. Separate approval is required for any future energized tests and for any later release of the hold. |

Public documentation supplies no power-circuit implementation or professional
sign-off. The [electrical scope boundary](../ELECTRICAL_SCOPE_BOUNDARY.md) and
[review policy](process/review_policy.md) continue to apply.

## Unchanged artifacts still requiring controls review

The [full-machine reference](../firmware/README.md) and the
[staged firmware notes](https://github.com/sunnyday-technologies/M3-CRETE-FIRMWARE/blob/main/klipper/README.md)
are review inputs. The hold supersedes earlier operational instructions and
unsupported validation claims, including comments and console messages in
configuration files. In particular:

- `firmware/steppers.cfg`, `homing.cfg` and `z_tilt.cfg` still contain historical
  coplanarity/tramming assumptions; the last file does not establish a working
  probe arrangement. A global coordinate offset is not independent corner
  correction.
- M3-CRETE-FIRMWARE's `klipper/printer.cfg` retains force-move/jog and homing
  macros, placeholder non-Z axes and a coplanarity success message. They are
  unapproved source artifacts, not measurement or permission to operate.
- The firmware repository's `install.sh` can copy configuration and restart
  services; its completion text still points to Stage 1 motion macros. It has
  not been changed into an interlock by these documentation patches.
- Optional E-stop/power and resonance-measurement files remain unreviewed
  references. Their presence or inclusion is not professional acceptance.

## Disposition of the hold

**The hold remains in force after these documentation patches are reviewed or
merged.** A future controls-owned change must reconcile the installed system,
correct any configuration/comment discrepancies, and identify the approved
test plan and evidence. The project owner and the applicable qualified
controls, electrical and mechanical/safety reviewers must explicitly record
the scope of any subsequent commissioning authorization. Updating these
documents, completing this table or receiving a Klipper success message does
not release the hold or authorize printing.
