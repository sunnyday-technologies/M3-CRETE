"""
M3-CRETE BOM generator — derives a structural inventory and a hardware
fastener pack from the live m3_2_assembly.py output.

Outputs:
  CAD/bom_structural.csv  — one row per CAD part group
  CAD/bom_hardware.csv    — one row per fastener / hardware item
  CAD/BOM_README.md       — derivation rules + audit hints

Run:   cad_venv/Scripts/python.exe CAD/bom_generate.py
"""
import sys, os, csv, importlib.util
from collections import Counter, defaultdict
from OCP.BRepBndLib import BRepBndLib
from OCP.Bnd import Bnd_Box

HERE = os.path.dirname(__file__)

# ---------- Load assembly via the main script ----------
spec = importlib.util.spec_from_file_location("m3_asm",
                                              os.path.join(HERE, "m3_2_assembly.py"))
mod = importlib.util.module_from_spec(spec)
os.makedirs(os.path.join(HERE, "_preview"), exist_ok=True)
_devnull = open(os.path.join(HERE, "_preview", "null.txt"), "w")
sys.stdout = _devnull
spec.loader.exec_module(mod)
sys.stdout = sys.__stdout__

# Classify each named occurrence in its world pose, including coincident parts.
def name_for_dims(dims_sorted):
    if dims_sorted == (40.0, 80.0, 1000.0): return "cbeam"
    if dims_sorted == (20.0, 40.0, 1000.0): return "insert2040"
    if dims_sorted == (65.0, 69.0, 69.0):    return "bracket"
    if dims_sorted == (56.4, 56.4, 76.6):    return "motor"
    if dims_sorted == (69.3, 69.3, 76.6):    return "motor"     # Y motor, turned ~19 deg on the rail face
    if dims_sorted == (10.2, 23.9, 23.9):    return "vwheel"
    if dims_sorted == (14.0, 15.0, 15.0):    return "pulley"
    if dims_sorted == (14.2, 18.0, 18.0):    return "idler"      # id 93 envelope (20T toothless, 10 mm belt)
    if dims_sorted == (3.0, 88.0, 127.0):    return "plate"
    if dims_sorted == (20.0, 20.0, 20.0):    return "splice"
    if dims_sorted == (6.0, 40.0, 80.0):     return "shim"       # center-spreader shims, 6 mm
    if dims_sorted == (4.0, 80.0, 97.0):     return "zmount"     # id 75 printed plate, at the 2 Y-motor positions
    if dims_sorted == (6.0, 80.0, 100.0):    return "botmount"   # Z-post bottom plate, 6 mm
    # ymount: TODO add signature when user provides 4mm spacer plate STEP geometry
    if dims_sorted == (4.0, 160.0, 280.0):   return "tbracket"
    if dims_sorted == (5.0, 80.0, 80.0):     return "connector"
    if dims_sorted == (5.0, 30.0, 30.0):     return "idlerbrk"    # v3 placeholder (should stay zero)
    if dims_sorted == (3.0, 34.0, 36.0):     return "idlerbrk"    # id 66 printed Y idler plate
    if dims_sorted[0] == 1.5 and dims_sorted[1] == 6.0: return "belt"
    # Lead-screw Z (BOM v2.9.0)
    if dims_sorted == (68.0, 80.0, 86.5):    return "zmotormount"
    if dims_sorted == (28.1, 34.0, 45.0):    return "zholder"
    if dims_sorted == (8.0, 8.0, 1000.0):    return "leadscrew"
    if dims_sorted == (12.0, 20.0, 34.0):    return "nutblock"
    if dims_sorted == (19.0, 19.0, 20.0):    return "coupler"
    if dims_sorted == (7.0, 14.0, 14.0):     return "collar"
    if dims_sorted == (7.0, 22.0, 22.0):     return "brg608"
    return "part"

parts = []
for i, child in enumerate(mod.assy.children):
    bb = child.obj.moved(child.loc).BoundingBox()
    dims = tuple(sorted([round(bb.xmax - bb.xmin, 1),
                          round(bb.ymax - bb.ymin, 1),
                          round(bb.zmax - bb.zmin, 1)]))
    family = name_for_dims(dims)
    nm = child.name if family == "cbeam" else f"{family}_{i}"
    # The 8x16x5 thrust bearings share their bbox with the X-carriage bolt
    # heads; the thrust bearings are the ones on the Z-post tops.
    if dims == (5.0, 16.0, 16.0) and bb.zmin > 900:
        nm = f"thrust_{i}"
    parts.append((nm, bb.xmin, bb.xmax, bb.ymin, bb.ymax, bb.zmin, bb.zmax))

def tag_of(name):
    for p in ("zmotormount","zholder","leadscrew","nutblock","coupler","collar","brg608","thrust",
              "cbeam","insert2040","connector","idlerbrk","zmount","zcap","botmount",
              "ymount","tbracket","bracket","motor","vwheel","pulley",
              "idler","plate","splice","belt","shim","part","rail"):
        if name.startswith(p): return p
    return "other"

inv = Counter(tag_of(p[0]) for p in parts)

# ---------- Detect C-beam proximity pairs ----------
cbeams = [p for p in parts if p[0].startswith("cbeam")]
# Joints are found by bbox adjacency; frame spacers are 6 mm (2026-10-12), so
# allow the spacer plus 1 mm (was 5 mm for the old 4 mm spacers).
def touches(a, b, tol=7.0):
    _, ax0, ax1, ay0, ay1, az0, az1 = a
    _, bx0, bx1, by0, by1, bz0, bz1 = b
    return (ax0 - tol <= bx1 and bx0 - tol <= ax1 and
            ay0 - tol <= by1 and by0 - tol <= ay1 and
            az0 - tol <= bz1 and bz0 - tol <= az1)
joint_pairs = []
for i in range(len(cbeams)):
    for j in range(i + 1, len(cbeams)):
        if touches(cbeams[i], cbeams[j]):
            joint_pairs.append((cbeams[i][0], cbeams[j][0]))
N_JOINTS = len(joint_pairs)

# ---------- Structural BOM ----------
STRUCTURAL = [
    # name, qty, dims_mm, material, role
    ("C-beam 4080 1m extrusion",          inv["cbeam"],       "40 x 80 x 1000", "Aluminum", "Released primary members: 4 Z posts, 5 static Y members, 2 moving Y rails, 4 top X segments and 2 X-gantry segments"),
    ("Internal 2040 splice insert", inv["insert2040"], "20 x 40 x 1000", "Aluminum", "One per spliced X member (BOM item 65)"),
    ("Printed Z motor mount / Y-spacer",  inv["zmount"],      "80 x 97 x 4",    "PETG / CCF", "id 75 plate, dropped (BOM v2.13.0): Y motors bolt straight to the C-beam face (owner, 2026-10-12)"),
    ("Printed Z-post bottom plate",       inv["botmount"],    "80 x 100 x 6",   "PETG / CCF", "Spacer between Z-post and bottom Y rail; the bottom holder rests on it"),
    ("Printed Z motor mount (lead screw)", inv["zmotormount"], "80 x 68 x 86.5", "PETG / CCF", "Older boxed mount in the released STEP. BOM item 24 also links the standalone R2 pair."),
    ("Printed Z bottom holder / hard stop", inv["zholder"],   "34 x 28 x 45",   "PETG / CF-Nylon", "608ZZ seat at the screw bottom; top face is the Z hard stop"),
    ("Tr8x2 lead screw 1000 mm",          inv["leadscrew"],   "8 x 1000",       "Stainless", "Z drive, one per post"),
    ("Tr8x2 nut block",                   inv["nutblock"],    "34 x 20 x 12",   "POM / brass", "On each Z carriage plate, inside the post channel"),
    ("Shaft coupler 8 x 8 mm",            inv["coupler"],     "19 x 20",        "Aluminum", "Z motor to lead screw"),
    ("Lock collar 8 mm",                  inv["collar"],      "14 x 7",         "Aluminum / steel", "Above and below each Z motor-mount floor"),
    ("Thrust bearing 8 x 16 x 5",         inv["thrust"],      "16 x 5",         "Steel", "Between each lock collar and the Z motor-mount floor"),
    ("608ZZ bearing",                     inv["brg608"],      "22 x 7",         "Steel", "Z lead-screw bottom support, in the bottom holder"),
    ("Printed Y-motor 4mm spacer",        inv["ymount"],      "TBD",            "PETG / CCF", "Legacy 4mm Y-motor spacer (id 81, deprecated); should stay zero"),
    ("Printed center T-gusset",           inv["tbracket"],    "280 x 160 x 4",  "PETG / CCF", "Top spreader / X-rail junction reinforcement"),
    ("Legacy L-bracket NEMA23 / T-slot",  inv["bracket"],     "65 x 69 x 69",   "Aluminum / steel", "Should be zero; replaced by printed mounts"),
    ("Stepper motor NEMA23",              inv["motor"],       "56.4 x 56.4 x 76.6", "Steel", "4 Z + 2 Y + 1 X (X bolts to the outer X-carriage plate)"),
    ("V-wheel (XL solid polycarbonate)",  inv["vwheel"],      "24 x 11",        "Polycarbonate / steel", "Gantry running on C-beam V-grooves"),
    ("GT2 timing pulley",                 inv["pulley"],      "20T 8mm bore",   "Aluminum",  "Drive pulleys: 2 Y (10 mm belts) + 1 X (6 mm belt)"),
    ("Smooth idler pulley",               inv["idler"],       "18 x 14.2",      "Aluminum",  "Y belt return idlers, 20T toothless for the 10 mm belt"),
    ("Printed Y idler plate",             inv["idlerbrk"],    "36 x 34 x 3",    "PETG / CCF", "id 66, on the Y-rail channel floor under each idler: 2 M5 into floor-slot T-nuts, M5 axle hole"),
    ("Gantry plate",             inv["plate"],       "127 x 88 x 3",   "Aluminum",  "Gantry plates: 4 Z carriage + 2 Y gantry + 2 X carriage"),
    ("Belt segments", inv["belt"], "as modeled", "Belt", "Modeled belt segments. See BOM items 10 and 15 for purchasing lengths."),
    ("Unclassified occurrences", inv["part"], "varies", "unspecified", "Count of remaining unclassified shapes, including hardware."),
    ("Center-spreader 6mm shim",          inv["shim"],        "80 x 6 x 40",    "Aluminum / steel", "Spacer between flat C-beam end and Z-post"),
    ("4080 corner connector plate (L/T)", inv["connector"],   "80 x 80 x 5",    "Steel",     "5-hole bracket at every perpendicular C-beam joint"),
]
with open(os.path.join(HERE, "bom_structural.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["item", "qty", "dims_mm", "material", "role"])
    w.writerows(STRUCTURAL)

# ---------- Hardware BOM (rule-derived) ----------
N_CBEAM_JOINTS    = N_JOINTS
# Bounding-box adjacency does not classify joint hardware.
N_UNCLASSIFIED = N_JOINTS - inv["connector"]
N_VWHEEL          = inv["vwheel"]
N_VWHEEL_ECC      = N_VWHEEL // 2          # eccentric spacers — one side only
N_VWHEEL_STD      = N_VWHEEL - N_VWHEEL_ECC
N_IDLER           = inv["idler"]
N_MOTOR           = inv["motor"]
N_BRACKET         = inv["bracket"]
N_BOTMOUNT        = inv["botmount"]
N_SHIM            = inv["shim"]
N_ZMOTOR          = inv["zmotormount"]         # one Z motor per lead-screw mount
N_XMOTOR          = 1                          # belt-and-pinion X, bolted to the outer X-carriage gantry plate (id 84)
N_YMOTOR          = N_MOTOR - N_ZMOTOR - N_XMOTOR
N_NUTBLOCK        = inv["nutblock"]
N_ZHOLDER         = inv["zholder"]

HARDWARE = [
    # item, qty, size, notes
    # --- C-beam joints (5 screws per corner per user) ---
    ("L-corner plate (5-hole 4080)",                   inv["connector"], "5-hole 4080 series", f"Perpendicular C-beam joints (modeled in CAD)"),
    ("Unclassified C-beam proximity pairs",            N_UNCLASSIFIED, "geometry only", "Includes perpendicular joints and inline splices. See BOM items 5 and 65 for the splice design."),
    ("M5 button-head SHCS",                            N_CBEAM_JOINTS * 5, "M5 x 10 mm",        "C-beam joint screws (5 per joint)"),
    ("M5 drop-in T-nut",                               N_CBEAM_JOINTS * 5, "M5, 4080 series",   "Mating T-nuts in C-beam slots"),

    # --- V-wheels (M5x40 + nyloc + 2 washer + spacer) ---
    ("M5 SHCS",                                        N_VWHEEL,  "M5 x 40 mm",        "V-wheel axle bolt"),
    ("M5 nyloc nut",                                   N_VWHEEL,  "M5",                "V-wheel axle nut"),
    ("M5 flat washer",                                 N_VWHEEL * 2, "M5",             "Each side of v-wheel stack"),
    ("Eccentric spacer 6mm (1/4 \")",                  N_VWHEEL_ECC, "6 mm OAL",       "ONE side of each wheel pair"),
    ("Standard precision spacer 6mm",                  N_VWHEEL_STD, "6 mm OAL",       "OTHER side of each wheel pair"),

    # --- Idlers ---
    ("M5 SHCS",                                        N_IDLER, "M5 x 30 mm",          "Smooth idler axle"),
    ("M5 nyloc nut",                                   N_IDLER, "M5",                  "Idler axle nut"),
    ("M5 flat washer",                                 N_IDLER * 2, "M5",              "Each side of idler"),
    # --- Y idler plates (id 66, 2 screws into the channel-floor slots each) ---
    ("M5 SHCS",                                        inv["idlerbrk"] * 2, "M5 x 10 mm", "Y idler plate to the channel-floor slots"),
    ("M5 drop-in T-nut",                               inv["idlerbrk"] * 2, "M5, 4080 series", "Channel-floor T-nuts for the Y idler plates"),

    # --- Motors (NEMA23 face × 4 fasteners per motor) ---
    # X motor bolted straight to the outer X-carriage gantry plate (owner,
    # 2026-10-13): through the plate and the flange's pass-through holes.
    ("M5 SHCS",                                        N_XMOTOR * 4, "M5 x 16 mm", "X motor through the X-carriage gantry plate and its flange"),
    ("M5 nut",                                         N_XMOTOR * 4, "M5",         "X motor flange nuts (pass-through holes)"),
    ("M5 SHCS",                                        N_ZMOTOR * 4, "M5 x 16 mm",     "Z motor through its flange and the mount's 8 mm top plate"),
    ("M5 nut",                                         N_ZMOTOR * 4, "M5",             "Z motor-mount nut traps"),

    # --- Lead-screw Z ---
    # Bolted in reverse (owner, test-fitted on SN 001): through the carriage
    # plate's holes into the nut block, with a nut inside the C-beam opening if needed.
    ("M5 SHCS",                                        N_NUTBLOCK * 2, "M5 x 20 mm",   "Z nut block, through the carriage plate into the block"),
    ("M5 nut",                                         N_NUTBLOCK * 2, "M5",           "Z nut block bolts, inside the C-beam opening if needed"),
    ("M5 SHCS",                                        N_ZHOLDER * 2, "M5 x 20 mm",    "Z bottom holder into the channel-floor slots"),
    ("M5 drop-in T-nut",                               N_ZHOLDER * 2, "M5, 4080 series", "Channel-floor T-nuts for the Z bottom holders"),

    # --- Printed motor mount / spacer plates ---
    # Y motor bolted straight to the C-beam face slots, no plate (owner,
    # 2026-10-12): turned ~19 deg so one diagonal hole pair lands on the two
    # face-slot centrelines, so 2 bolts per motor into T-nuts.
    ("M5 SHCS",                                        N_YMOTOR * 2, "M5 x 16 mm", "Y motor through its flange into the C-beam face slot"),
    ("M5 drop-in T-nut",                               N_YMOTOR * 2, "M5, 4080 series", "Mating T-nuts for the Y-motor bolts"),
    ("M5 SHCS",                                        N_BOTMOUNT * 2, "M5 x 16 mm", "Z-post bottom plate to Z-post"),
    ("M5 drop-in T-nut",                               N_BOTMOUNT * 2, "M5, 4080 series", "Mating T-nuts for Z-post bottom plates"),

    # --- Legacy L-brackets to rail (should remain zero) ---
    ("M5 SHCS",                                        N_BRACKET * 4, "M5 x 10 mm",    "Bracket rail face"),
    ("M5 drop-in T-nut",                               N_BRACKET * 4, "M5, 4080 series", "Mating T-nuts for bracket rail face"),

    # --- Shims ---
    ("M5 SHCS",                                        N_SHIM, "M5 x 16 mm",            "Through C-beam web into shim/Z-post"),
    ("M5 drop-in T-nut",                               N_SHIM, "M5, 4080 series",       "Anchor in Z-post slot"),
]
with open(os.path.join(HERE, "bom_hardware.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["item", "qty", "size", "notes"])
    w.writerows(HARDWARE)

# ---------- Aggregate M5 totals (across line items) ----------
m5_totals = defaultdict(int)
for item, qty, size, _ in HARDWARE:
    if item.startswith("M5") and "SHCS" in item:
        m5_totals[size] += qty
    elif item.startswith("M5 nyloc"):
        m5_totals["M5 nyloc nut"] += qty
    elif item == "M5 nut":
        m5_totals["M5 nut"] += qty
    elif item.startswith("M5 flat washer"):
        m5_totals["M5 flat washer"] += qty
    elif item.startswith("M5 drop-in T-nut"):
        m5_totals["M5 T-nut"] += qty

# ---------- README ----------
with open(os.path.join(HERE, "BOM_README.md"), "w", encoding="utf-8") as f:
    f.write("# M3-CRETE BOM\n\n")
    f.write("Auto-generated by `bom_generate.py` from the live `m3_2_assembly.py`\n")
    f.write("output. Re-run any time the assembly script changes.\n\n")
    f.write("This inventory counts modeled bodies. For procurement planning use [bom/data.json](../bom/data.json) and its separate hardware pack. The 27 proximity pairs include different joint types. Item 5 lists 12 internal connector bars across the three X splices. Wheel spacer counts require reconciliation against the installed stack.\n\n")
    f.write("## Structural BOM\n\n")
    f.write(f"Source: assembly traversal of `m3_2_assembly.py` (current part count: {len(parts)}).\n\n")
    f.write("See `bom_structural.csv`.\n\n")
    f.write("## Hardware BOM derivation rules\n\n")
    f.write("Fastener quantities are planning estimates derived from the structural inventory.\n\n")
    f.write(f"### C-beam joints: {N_CBEAM_JOINTS} proximity pairs\n\n")
    f.write("A 7 mm bounding-box test includes the 6 mm spacers. The legacy fastener allowance uses five screws and five T-nuts per pair. Joint type, counts and fit require separate review.\n\n")
    f.write("Joint pairs:\n\n")
    for a, b in sorted(joint_pairs):
        f.write(f"- {a} <-> {b}\n")
    f.write("\n### V-wheels\n\n")
    f.write(f"{N_VWHEEL} wheels. Each: 1× M5×40 SHCS, 1× M5 nyloc, 2× M5 washer.\n")
    f.write(f"Half ({N_VWHEEL_ECC}) get eccentric spacers (one side per wheel pair),\n")
    f.write(f"the other half ({N_VWHEEL_STD}) get standard precision spacers.\n\n")
    f.write("### Motors / printed mounts\n\n")
    f.write(f"{N_XMOTOR} X motor bolted straight to the outer X-carriage gantry plate (id 84) × 4 M5×16 + 4 M5 nuts.\n")
    f.write(f"{N_ZMOTOR} Z motors × 4 M5×16 + 4 M5 nuts in the lead-screw mount's nut traps.\n")
    f.write(f"{N_YMOTOR} Y motors, turned ~19° (one diagonal hole pair on the two face slots) and bolted straight to the C-beam face × 2 M5×16 + 2 T-nuts.\n")
    f.write(f"{N_BRACKET} brackets × 4 rail-face screws (M5×10) + T-nuts = {N_BRACKET*4} pairs.\n")
    f.write("Note: the CAD places the X motor against that plate roughly; its hole\n")
    f.write("pattern there is not modeled yet.\n\n")
    f.write("### M5 fastener totals (sum across all line items)\n\n")
    f.write("| Item | Qty |\n|---|---|\n")
    for k in sorted(m5_totals):
        f.write(f"| {k} | {m5_totals[k]} |\n")
    f.write("\n### Things NOT in this BOM (intentionally)\n\n")
    f.write("- Belt clamps (per user: will be added inline as pin joints)\n")
    f.write("- Pulley grub screws (pre-installed from supplier)\n")
    f.write("- X-axis belt-and-pinion drivetrain details (belt clamps, idlers on the carriage)\n")
    f.write("- Cable management (covered by drag chain + sleeving + glands in main BOM)\n")
    f.write("- Mechanical motion endstops / limit switches are absent from this reference BOM. Bottom Z homing using StallGuard remains design intent, with commissioning on hold; qualified controls review must determine sensing adequacy and whether an additional homing probe is needed. See the [review requirements](../docs/z-commissioning-hold.md).\n")
    f.write("- Mechanical M16 leveling feet are absent from the reference frame (2026-04-21). This does not establish a working probe, gantry tramming or ground-height mapping.\n")
    f.write("- Enclosure panels / HEPA / LED / carbon fiber — per the project exclusions\n")
    f.write("- Power supply, electronics, wiring\n")

print(f"BOM generation complete:")
print(f"  Parts traversed:  {len(parts)}")
print(f"  C-beam joints:    {N_CBEAM_JOINTS}")
print(f"  Files written:    bom_structural.csv, bom_hardware.csv, BOM_README.md")
print()
print("M5 fastener totals:")
for k in sorted(m5_totals):
    print(f"  {k:20s}  {m5_totals[k]}")
