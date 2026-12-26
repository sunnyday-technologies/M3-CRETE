# M3-CRETE Project Context

## Public Safety / Liability Boundary

This repository is a public experimental open-hardware reference for M3-CRETE.
It must not provide public AC mains wiring instructions, control-panel build
instructions, facility-connection instructions, safety-rated E-stop circuit
designs, structural concrete approval guidance, or certification claims.

Codex and other agents must not create or modify AC mains schematics, 48 V
high-current distribution diagrams, grounding/bonding instructions,
contactor/breaker wiring, emergency-stop power circuits, or UL/NRTL/AHJ
instructions unless exact approved text is supplied by the owner and the issue
is explicitly scoped for that work.

Do not introduce claims that M3-CRETE is certified, UL approved, OSHA
compliant, safe, school-safe, jobsite-ready, turnkey, plug-and-play,
structural, load-bearing, or code-compliant. Prefer wording that frames
M3-CRETE as an experimental reference design for qualified technical teams in
controlled R&D, laboratory, or supervised institutional environments.

If a change touches safety, disclaimers, terms, electrical boundaries, BOM power
components, build instructions, certification language, or structural-use
claims, mark the PR as requiring owner review and the applicable professional
review.

## Project Identity
- **Name:** M3-CRETE (Mobile, Modular, Meter³)
- **Type:** Open-source concrete 3D printer motion system
- **License:** CERN-OHL-W-2.0 (CAD/Components/ is CC BY-SA 4.0)
- **Repo:** `github.com/sunnyday-technologies/M3-CRETE`
- **Live site:** m3-crete.com (commercial Cloudflare site)
- **BOM viewer:** bom.m3-crete.com/bom (static JSON, client-side rendering)
- **Parent company:** Sunnyday Technologies, Appleton WI

## M3-2 Specifications (Default Build)

> **Current Z status (2026-11-29): commissioning ON HOLD.** The owner-requested
> reconciliation follows commit `8fd1cc614f9e6c5746fef97081c7526c776ed25a`.
> Bottom homing remains design intent, with no preliminary trip to the top.
> Read `docs/z-commissioning-hold.md` before changing motion-related claims.
> Earlier commissioning comments and hardware-validation claims do not release
> the hold. Do not enable motion or alter runtime configuration as part of this
> documentation work. Existing safety boundaries and Git approvals still apply.

> For the released M3-2, use `CAD/m3_2_assembly.py`, the October 22 STEP and
> `bom/data.json`. CADCLAW's frame canon describes a separate benchmark with
> different lower rails and carriage plate choices. Its 2080 lower static rails do
> not describe the moving Y rails or the serialized October release. See `docs/m3-2-design-status.md`.

- **Nominal design envelope:** X 2000 x Y 1000 x Z 1000 mm. Usable travel, toolhead clearances and coordinate limits require installed-machine measurement and qualified review; these dimensions are not firmware limits.
- **Frame (2026-04-14 update):** **4080 C-Beam** primary structure. The release shows 17 lengths. Three modeled 2040 inserts bridge the X splices (item 65). **ALL 1000mm standard lengths** — shipping-constrained, single-SKU procurement. C opening points **inward** toward the printer cube (belt path runs inside the C). Supersedes the 2080/2040 + 1200mm plan from 2026-04-07.
- **X-axis:** 2x 1000mm 4080 spliced = 2000mm nominal span, not verified usable travel. Each 2 m member (on M3-2: the 2 top X frame members + the X-gantry) is spliced with **one centered 1000mm 2040 insert** filling the C-channel, 500mm each side of the joint, anchored at each end by a small purchased or printed L-bracket into the C-beam's T-slot and the drilled hole in the 2040's end (bom/data.json ids 65, 85), **+ 4 straight-line slot connector bars** (id 5). Frame members take the bars in their top and bottom V-slots; the X-gantry takes them in its front and back slots, because the wheels run in its top and bottom slots and the X belt lies in its top slot (owner, 2026-10-13). Corner joints use T-plate or L-plate 5-screw connectors at every 4080 junction. **NO external reinforcement on the X-gantry beam** — the X-carriage is 2-sided (V-wheels on top AND bottom of exterior), so any protrusion past the 40mm faces blocks carriage travel.
- **Y-axis:** 2x parallel 4080 C-Beam gantry rails, 1000mm span, dual motors (anti-racking)
- **Z-axis (2026-10-11 reference; commissioning on hold):** 4x independent posts, each with a NEMA23 on top turning a Tr8x2 lead screw (bom/data.json ids 87-91). Bottom homing using StallGuard motor-load sensing is the design intent; sensing adequacy and any additional probe remain controls-review decisions. Supersedes the belt-driven Z. CAD (2026-10-12, BOM v2.9.0): derived GrokBot motor mount on each post top (id 24) with a lock collar + 8x16x5 thrust bearing on each side of its floor (ids 90, 92); screw on the C-channel centreline 5 mm inside the open face; Tr8x2 nut block on the carriage plate (id 87), which runs about 1 mm off the post's open face (SN 001; BOM v2.12.0); 608ZZ (id 89) in a printed bottom holder that is also the hard stop (id 91). Frame spacers at the post-to-end-beam joints are 6 mm (measured on SN 001, 2026-10-12). The historical CAD-derived carriage stroke (728.87 mm, associated with `CAD/z_travel.py`) is a review input, not verified usable travel or authority to set `position_max`.
- **Gantry beam:** two 1000 mm 4080 C-Beams spliced along X, carried by the dual Y carriages
- **Motion:** GT2 belts on X/Y, Tr8x2 lead screws on Z, polycarbonate V-wheels on all axes
- **Motors:** 7x NEMA23 8mm shaft (1X + 2Y + 4Z). The pumping system is a separate, related project (see Product Decisions).
- **Controller reference:** BTT Kraken + Raspberry Pi 5 + Klipper. The actual board revision, driver hardware, Klipper driver declaration and sense resistors must be reconciled by qualified controls review; historical driver labels are not installed-hardware evidence.
- **Printhead:** 1.5kg target, 1" Male NPT pipe connection, counter-weighted hose

## Model Variants
- **M3-1:** X 1000 x Y 1000 x Z 1000 mm nominal design envelope (no splice, all single-piece extrusions)
- **M3-2:** X 2000 x Y 1000 x Z 1000 mm nominal design envelope (default, X-axis spliced)
- **M3-4 (discontinued 2026-10-13):** was 2000x2000x1000mm. Its Y-gantry rails carry the Y belt inside the C-channel, so they can't take the centered 2040 splice.
- Variants configured in `config.js` MODEL_VARIANTS with quantity overrides

## Key Files
| File | Purpose |
|------|---------|
| `bom/data.json` | **BOM source of truth** — v2.20.0; 74 reference entries, 203 approved supplier options (208 records incl. legacy `approved: false`), 37 named suppliers, 12 categories. Public pages get these counts from the build (`{{BOM_*}}` tokens in `scripts/build-cloudflare-pages.ps1`) |
| `bom/index.html` | BOM viewer (static, loads data.json, multi-supplier selection) |
| `config.js` | Model variants, category order, project metadata |
| `CAD/Components/` | OpenBuilds STEP parts library (70 files, CC BY-SA 4.0) |
| `CAD/Advanced/` | Extended/compatible parts (76 files) |
| `CAD/m3_2_assembly.py` | CadQuery assembly script: loads `CAD/M3-2_V1.0_baseline.step`, writes a local candidate for verification before promotion to `CAD/M3-2_Assembly.step` |
| `CAD/z_travel.py` | Derives Z carriage stroke from the CAD assembly; installed usable travel and firmware limits still require measurement and controls review |
| `CAD/derive_z_motor_mount.py`, `CAD/z_bottom_holder.py` | Generate the Z motor mount (from the GrokBot STEP) and the Z bottom bearing holder in `CAD/Custom/` |
| `migration-005-supplier-coverage.sql` | Historical — data now in data.json |
| `supabase-schema.sql` | Historical — Supabase removed, kept as reference |

## CadQuery Environment
- **Venv:** `cad_venv/` (gitignored, Python 3.11 + CadQuery 2.7.0); any Python 3.11 environment with CadQuery 2.7 works
- **Assembly input:** `CAD/M3-2_V1.0_baseline.step` (LFS): the 146-part V1.0 assembly. The Fusion export it came from (`M3-2_V1.0.step`) is no longer available.
- **Standalone mount:** BOM item 24 links the matching R2 STEP/STL, quantity four. The assembly generator, released STEP and assembly renders use the older boxed mounts.
- **Assembly output:** `CAD/M3-2_Assembly.step` (LFS, 158 occurrences, 5,134,822 bytes); 32 wheels including eight on the dual-plate X carriage (reference placement approved 2026-10-22). Shared C-beam definition, `write_pcurves=False`, exact geometry-record sharing and conservative whitespace compaction through `CAD/step_compact.py` remain unchanged. Generator writes a local candidate first; preserve previous exports in Git LFS history. Reference placement approval does not establish fastening fit, preload, or physical validation.
- **Probe script:** `CAD/probe_steps.py` (bounding box inspector for STEP files)
- **Self-check harness:** `CAD/self_check.py` (inventory / interference / layout audit, lead-screw stack, firmware `position_max` vs measured Z travel — run before and after any model changes)

## BOM Viewer Features (shipped 2026-03-31)
- Multi-supplier selection (click chips to toggle suppliers on/off)
- Coverage tracking with progress bar (green/amber/red)
- Per-part auto-supplier assignment when chip clicked
- Quantity adjusters (+/- per part)
- "I have this" exclusion checkboxes
- Buy/Print/CNC toggle on fabricated parts
- CSV + JSON export with supplier filter
- "Suggest Supplier" opens GitHub Issue
- Model variant selector (M3-1 / M3-2)
- CAD Library panel linking STEP files

## Mechanical Audit Findings (2026-03-31)
### Resolved
- Universal gantry plate works on 2040 AND 2080 (verified)
- Smooth idler pulleys (14x) added to BOM
- Idler pulley mounting plates added to BOM (was a build-blocker)

### Open Items
- Z carriage vs cross brace clearance — needs CAD verification
- Belt tensioning method — motor mount slotted holes, document in assembly guide
- Drag chain end brackets — verify included with chain or add to BOM
- Splice gap — verify internal connectors are flush so V-wheels ride smoothly

## Supplier Strategy
- **No US manufacturer makes V-slot** — all imported from China
- **Bonnell Aluminum / TSLOTS** (Niles, MI — 3hrs from Appleton) makes T-slot. Custom V-groove die possible (~$1,500 tooling)
- **MakerStore USA** (Atoka, OK) — US warehouse, full V-slot ecosystem, domestic shipping
- **Bulkman3D** — China factory-direct, best bulk pricing, bad shipping costs
- **Amazon** — electronics, wiring, fasteners (sourcing channel for the SKUs Amazon does well)

## Product Decisions
- **Pump system is OUT OF SCOPE** — M3-CRETE focuses on the motion system; the printhead connects to any commercial or community pump capable of feeding a 1" Male NPT line at the required pressure.
- Commercial pump references kept as informational in BOM (MAI, M-Tec, StoneFlower)
- Frame stiffener for 2m+ spans: aluminum rectangular tube recommended (not steel — galvanic corrosion)
- **Pumping is a separate, related project** (owner decision 2026-10-12). The reference machine uses a MAI 2PUMP Pictor. Pump motors and pump drives belong to that project, not to M3-CRETE: keep M3-CRETE copy focused on the motion system.

## Out of Scope for This Build
- No HEPA filter, carbon fiber bars, or LED lights on this build
- Custom plates: source from Bulkman3D or Maker Store
- BOM viewer: static JSON architecture (no third-party backend)
- V-Slot ecosystem: community-maintained as of May 2025 (CC BY-SA 4.0)

## Git Hygiene
- **Never push without Nick's explicit approval**
- `.gitignore` covers: `.Codex/`, `conversation-summary.md`, `cad_venv/`, `NEMA_CRETE/`
- The temp clone at `D:\m3crete_fix\` should be deleted once CadQuery venv is moved
- Commit messages carry no co-author trailers

## CAD Assembly Status (2026-04-07) — v0.2.0, 101 parts ⚠️ SUPERSEDED

> ⚠️ **Historical only. Current strategy is in the "2026-04-14" section below.**
> April 7 used 2040/2080 V-slot at 1200mm. April 14 switched to 4080 C-beam at 1000mm due to shipping constraints, and corner joints moved to T/L-plate 5-screw connectors.

### Extrusion Strategy (updated 2026-04-07)
- **ALL standard 1200mm lengths** — no 1000mm, no custom cuts
- **Stacked/layered corners** — full-length rails alongside posts for max rigidity
- **Single SKU per profile** — simplifies procurement and kit packaging
- **2040 x 1200mm: 9 needed** (4 posts + 3 top braces + 2 bottom braces)
- **2080 x 1200mm: 8 needed** (4 top X-rails + 2 Y-rails + 2 gantry beam)

### Plate Strategy (updated 2026-04-07)
- **Z-carriage: 8 plates** (sandwich pairs, 2 per corner)
- **Y-gantry: 2 plates** (ride Y-rails, carry gantry beam ends)
- **X-carriage: 2 plates** (sandwich gantry beam for printhead)
- **1mm running gap** between Z-carriage and Y-gantry plates
- **Total: 12 gantry plates** (all V-Slot Gantry Plate 20-80mm)

### Assembly Components
| Component | Qty | Notes |
|-----------|-----|-------|
| 2040 posts | 4 | Full height 1200mm, rz=90 (40mm X face) |
| 2080 top X-rails | 4 | 2 front + 2 rear, spliced at X=1200 |
| 2040 top Y-braces | 3 | Left, center (splice), right |
| 2040 bottom Y-braces | 2 | Left + right only (open front/back) |
| 2080 Z-platform Y-rails | 2 | Left + right, carry gantry |
| 2080 gantry beam | 2 | Spliced at center, full X span |
| Gantry plates | 12 | 8 Z-carriage + 2 Y-gantry + 2 X-carriage |
| V-wheels | 32 | 16 Z + 8 Y + 8 X |
| Eccentric spacers | 32 | 1 per wheel |
| NEMA23 motors | 7 | 4 Z + 2 Y + 1 X |
| Motor mount plates | 4 | Z-axis only |
| GT2 pulleys 20T | 3 | Y + X motors (Z uses hub disks) |
| Hub disks | 4 | Z-axis, belt wraps over top brace |
| Smooth idler pulleys | 8 | 4 Z-bottom + 2 Y-front + 2 X-ends |
| Idler plates | 4 | Z-axis bottom mounts |
| Cube connectors | 4 | X-rail splice joints |
| GT2 belts | 7 | 4 Z + 2 Y + 1 X (lime green) |
| Drag chains | 3 | X + Y + Z cable management |

### Z-Motor Configuration
- Motors STRADDLE top Y-brace (body above, shaft down)
- Hub disk below brace routes belt over brace and down to carriage
- Belt path: hub disk -> down post -> bottom idler -> up to carriage

### Next Steps
- Fine-tune plate/rail alignment in Fusion (1mm running gaps)
- Verify no volume intersections
- BOM cross-reference final audit

## Design Exclusions and Review-Dependent Choices

Reference BOM choices and exclusions for M3-CRETE. Sensing adequacy remains
subject to the commissioning hold and qualified controls review.

### Homing sensing — qualified review required

The reference BOM omits mechanical motion endstops; DIN-rail end-stop clamps
are a different component. The November 29 hold supersedes the earlier blanket
exclusion of additional homing sensors. Bottom Z homing using StallGuard is
design intent, not validated sensing or proof of coplanarity. A qualified
reviewer must establish adequacy at all four corners and whether a separate or
more sensitive homing probe is required. Do not remove a review requirement
because a historical BOM or note says "no endstops."

### Leveling feet — reference BOM status (2026-04-21)

The reference frame omits mechanical M16 feet; they were removed from the
SN 001 buy list. This is not evidence of an implemented probe or validated
leveling. Gantry geometry, the fixed Z datum and future ground-height mapping
are separate review topics under `docs/z-commissioning-hold.md`.

### ❌ NO external reinforcement on X-gantry beam (2026-04-22 decision)

The X-carriage is 2-sided — V-wheels ride on BOTH top and bottom of
the gantry beam exterior. Any external hardware (L-brackets, gussets,
plates) on the 40mm top/bottom faces of the 4080 C-beam protrudes
into the wheel path and blocks carriage travel. All reinforcement
must be INTERNAL (inside the C-channel) or BELOW the wheel-contact
zone (where the slot-linking kit fits).

Splice (owner, 2026-10-13): **one 1000mm 2040 insert centered in
the 4080 C-channel**, 500mm each side of the joint, friction-fit
and anchored at each end by a small purchased or printed
L-bracket (bom/data.json ids 65, 85; no adhesive), plus 4 slot connector bars (id 5) in the gantry's front
and back slots. Its top and bottom slots carry the wheels and the X
belt. Frame members get one insert each too, with their bars in the
top and bottom V-slots. M3-2's 3 inserts (2 top X frame members +
the X-gantry) come from existing 1m stock (Maker Store
LR-2040-B-1000, 3 allocated for SN 001).

### ❌ NO 5-hole 90° joining plate for X-axis splice (2026-04-22 decision)

Superseded by the **straight-line slot-linking kit** (id 5 —
Straight Line Internal Connectors, 20-Series) PLUS the internal
2040 reinforcement above. The slot-linking kit fits inside the
T-slot channels and sits below the wheel path → no exterior
protrusion. External 5-hole plates were redundant AND would have
interfered with the X-carriage wheel zone on the gantry beam.

The earlier optional 6 mm frame splice plate (item 82) is deprecated. Current M3-2 procurement uses the centered 2040 insert and slot bars.

### ❌ NO HEPA filter, carbon fiber bars, or LED lights
### ✅ Static JSON architecture (no third-party backend; see bom.m3-crete.com/bom)
### ✅ Custom plates: source from Bulkman3D or Maker Store
### ✅ V-Slot ecosystem: community-maintained as of May 2025 (CC BY-SA 4.0)

## NEMA23 Motor Mount Fastening (updated 2026-10-12)

Nick's NEMA23 motors have **PASS-THROUGH mounting holes, not tapped**.
The motor body does NOT accept bolts directly — bolts pass through the
motor flange and are secured by a nut or T-nut on the far side.

Per motor role (`bom/m3-2-final-hardware-pack.json` carries the counts):
- **Y motors (2):** bolted straight to the Y rail's C-beam face, **no
  plate** (id 75 deprecated in BOM v2.13.0). Each is turned about 19° off
  parallel so one diagonal hole pair lands on the two face-slot
  centrelines, which also centres it on the C-channel; it takes **2× M5 ×
  16 + 2× M5 drop-in T-nuts**, and nothing else. The 20.6 mm shaft is
  0.6 mm longer than the channel is deep, so SN 001 drills a clearance
  hole in the channel floor (Nick, 2026-10-12).
- **Z motors (4):** 4× M5 × 16 through the flange and the printed
  lead-screw mount's top plate (bom/data.json id 24) into M5 nuts in its
  nut traps.
- **X motor (1):** no separate mount. It bolts straight to the outer
  X-carriage gantry plate (bom/data.json id 84) with **4× M5 × 16 + 4× M5
  nuts** through the plate and the flange's pass-through holes (Nick,
  2026-10-13). The CAD places the motor against that plate only roughly;
  its hole pattern there is not modeled yet.

Material: EEEEE 880pc Amazon kit covers M5 nuts. Loctite Blue 243
(~$8/bottle) handles the thread-locking. No heat-set inserts needed —
the printed mounts are CLEARANCE parts, not threaded anchors.

## CAD Assembly Status (2026-04-14) — v0.3 IN PROGRESS

**✅ Model state (2026-04-22):** Verified current. Splice + reinforcement strategy finalized — slot-linking kit + 3× 1m 2040 bars staggered inside X-gantry C-channel (center bar bridges splice 500mm each side, existing stock covers); 6mm plate optional backup for non-gantry frame splices. No CAD edits pending for this design change. *(Superseded 2026-10-13: one centered 2040 insert per 2 m member; see the X-axis line under M3-2 Specifications.)*

### Extrusion Strategy (supersedes 2026-04-07)
- **ALL 1000mm standard lengths** (not 1200mm) — driven by shipping constraints; single SKU per profile
- **Primary structure: 4080 C-Beam** replaces 2040/2080 V-slot for Z-posts and Y-gantry rails
- C opening points **inward** toward the printer cube (belt path inside the C)
- C-beam endcaps removed (not realistic); profile rotated 180° so the opening faces the interior
- Historical April quantity. Current M3-2 item 67 lists 17 modeled pieces plus one procurement spare.
- Source STEP: `CAD/Advanced/Linear Rail/C-Beam 40x80x1000 Linear Rail.step`

### Corner Joint Strategy
- **T-plate OR L-plate, 5 screws per corner** at every 4080-to-4080 junction
- The "flat plates" currently in the model are placeholders — replace with real supplier parts
- Supplier sourcing pending — Makerstore USA / Bulkman3D are the expected vendors

### Assembly Refinements (2026-04-14)
- **4mm shims** on Y-direction only (static frame side) — allow Y-gantry travel along Z-posts with proper 1mm running clearance and plate stackup. *(Superseded 2026-10-12: the post-to-end-beam spacers measure 6 mm on SN 001, and the CAD uses 6 mm.)*
- No shims in X-direction (2m axis) — Y-gantry shifts outward on Z-axis gantry plate carriage instead
- Rail orientation: bottom Y rail flat-on-top, top Y rail flat-on-top (avoid debris traps; bottom channel may host 2020 leg extensions)
- Tall C channel **always inward** (except up/down axis → down)

### Components to Add to BOM + Model
- Corner connector plates: **27** (T-plate/L-plate, 5-screw)
- Y-motor brackets: **2** (flat NEMA23 mount — cheaper than L-bracket)
- Idler axle brackets: **5**
- X-axis: dual plate sandwich, not yet modeled

### Open Items (2026-04-14)
- **Fix broken model** — run interference check with/without plates to identify clipping
- **Update BOM `data.json`** — quantities reflect old 1200mm/2080 era, needs full sweep for 4080 + 1000mm + corner bracket additions
- **Self-check harness** — reinstate before making further model changes (explicitly cited as "the best progression we had in past sessions")
- **Git history** — Nick decided NOT to rewrite (leave legacy .step blobs in history despite ~100MB bloat)

