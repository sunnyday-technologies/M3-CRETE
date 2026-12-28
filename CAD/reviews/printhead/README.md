# M3-2 with the M3-CRETE Printhead

[Download the full review STEP](https://media.githubusercontent.com/media/sunnyday-technologies/M3-CRETE/main/CAD/reviews/printhead/M3-2_Printhead_Exterior_Review.step) · [Printhead project](https://github.com/sunnyday-technologies/M3-CRETE-Printhead) · [Rotate both models](https://m3-crete.com/printhead/)

![M3-2 with the head mounted at the X carriage and a separate close-up](assembly-preview.png)

This stored-position assembly contains 365 printer and carrier components plus 19 printhead exterior components. It includes the open Z mounts, navy corner braces and provisional cable-chain hardware. The [October reference assembly](../../M3-2_Assembly.step) and the [frame-fit C study](../2026-12-C/README.md) retain their original geometry.

## Interface under review

The 310 mm head mounts on the front X-carriage plate. Its top is level with the modeled X motor. Photographs inform the exterior proportions. The assumed head axis is 62.5 mm forward of the plate, with a modeled maximum forward projection of 106.5 mm. Measured mounting depth, plate registration and hose or cable envelopes remain open.

With a 100 mm reserve below the diagnostic CAD ceiling, the rigid head top is 44.1 mm below both modeled top X rails. The four corner-brace bodies had zero common volume with the modeled head at the four sampled upper corner poses. These checks use the frame geometry in this file. Actual rail positions and the center-spreader section require confirmation.

## Two-plate cable-chain bridge

[Inspect the bridge in 3D](https://m3-crete.com/printhead/?view=bridge) · [Download the bridge and four modeled clamps](https://raw.githubusercontent.com/sunnyday-technologies/M3-CRETE/main/CAD/reviews/printhead/M3-2_Carriage_Bridge_Review.step)

![Chain landing between the plates and isolated bridge showing four seats and two slotted cable lands](bridge-detail.png)

The two plate centerlines are 45 mm apart. The bridge rests on two top-edge seats per plate. Each seat contacts 28.8 mm² in the STEP. Four provisional clamp screws bear on the plate faces. The moving chain terminal pivots midway between the plates and 21 mm left of their horizontal center. One slotted land faces the front extruder motor and the other faces the rear X motor.

At the stored pose the bridge and its clamps clear the printhead by 2.30 mm, the X motor by 1.90 mm, the wheels by 1.59 mm and the X beam by 13.24 mm. The incoming terminal link clears the raised lands vertically by 2.20 mm. The prior head-to-chain-mount overlap is resolved in this model. Check as-built clearances, clamp retention, cable diameter, bend radius and connector reach before adopting the interface.

The center route models 74 links over 1,850 mm with a vertical top pivot. Its envelope clears the modeled frame members checked at the stored position and four lower corner samples. At the four upper corners with the proposed 100 mm reserve, the bridge clears the corner-brace bodies. Upper chain stowage remains open. The direct return loses its vertical straight 310 mm above the stored pose. The nozzle reaches below the model origin at the lower diagnostic extreme. Physical bed and working-travel datums remain to be measured.

Use this revision for design review. Owner and qualified mechanical review are required before adopting mounting or build changes. The [Z commissioning hold](../../../docs/z-commissioning-hold.md) remains in effect.
