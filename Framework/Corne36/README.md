# Corne36 for Framework Laptop 16

**36-r1 is a routed engineering prototype for review and quotation.** It has not been built or tested on a laptop. The [42-key design](../Corne42/README.md) remains separate.

![KiCad top view with 36 One Key Modules](Review/Corne36-modules.png)

Each half rotates 12° with five finger columns and three thumb keys. The pitch within each half is 20.30 mm across columns and 19.05 mm between rows. Print the [A4 layout](Review/Corne36-plan-A4.pdf) in landscape at 100% and check the 50 mm scale bar. The [geometry](Review/geometry.json) and [initial placement report](Review/placement-check.json) describe the placement stage at 81feb05. Those removal counts predate routing. All 95 footprint positions and angles were preserved.

## Changes and checks

- The [schematic](PCB/Corne36-PCB.kicad_sch) and [four-layer board](PCB/Corne36-PCB.kicad_pcb) omit finger columns 1 and 13. Switch and LED row feeds now enter at column 2. Column chains use the internal OKM bridges. R4 and R5 are 27 Ω to match C25190. C25 and C26 are labelled 16 V.
- KiCad 10.0.7 reported no [ERC violations](Review/ERC.json) under the project rules, no [PCB errors](Review/DRC-PCB.json), no disconnected items and no schematic mismatches. The 36 warnings concern SMD module footprints with plated mounting slots. The [plate check](Review/DRC-AluPlate.json) is clean. See the [bare top](Review/Corne36-dessus.png) and [underside](Review/Corne36-dessous.png).
- An independent connectivity check on the saved copper found no opens or shorts. With the five internal contact pairs per OKM connected, 360 contacts reach 29 distinct networks including ground. The [QMK target](Firmware/readme.md) builds and its switch and LED mappings agree with the exported netlist. This assumes the modules have the specified contact bridges and polarity.
- The [aluminium plate](AluPlate/Corne36-AluPlate.kicad_pcb) and PCB have 36 matching centers. The narrowest nominal aluminium web is 2.45 mm. Verify seating, support heights, adhesive, insulation, pogo travel, flex and lid clearance in a physical stack before release. Resolve the 1 mm CAD plate placeholder versus the proposed 0.8 mm aluminium plate with bottom copper only.

## Manufacturer review

Quote a nominal 0.8 mm four-layer PCB with ENIG. CAD totals 0.8192 mm including mask. Confirm the finished stack, tolerances, USB differential impedance and panel tooling. Minimum via drill and diameter are 0.25 and 0.40 mm. The six small vias have a nominal 0.075 mm ring. Keep the 144 masked plated mounting slots and six positioning holes open.

Request epoxy fill and copper caps for [39 vias overlapping paste](Review/paste-overlapping-drills.csv). Coordinates are in KiCad board space, positive Y down. Twenty are locked thermal vias under U1 and U3. Move these with their respective packages if placement changes. Verify the CAM data and stencil before assembly.

The [BOM](Review/BOM-review-only.csv) and [CPL](Review/CPL-review-only.csv) cover 48 bottom placements across 18 part numbers. Package names describe the base packages. They omit the 36 separately fitted OKMs. The inherited supplier offsets for C25/C26 (+180°), U2 (−90°) and R12 (+90°) are already applied. Check the supplier preview for polarity, pin 1, rotations and centering, including R12, before approval. Request inspection of hidden joints on U1, U2 and U3.

Use the two CSV files together. U3 is the IS31FL3733-QFLS4-TR (JLCPCB C506251). The JLCPCB preview for this part needed a +90° offset to align pin 1 with the bottom-side triangle. The CPL already includes it (315°). Leave the KiCad footprint at −135° and recheck pin 1 against the bottom copper in the final placement proof. The previous IS31FL3733B variant used 225° in the CPL. A substitution needs a new placement check.

Keep configuration bits D5–D3 at zero for the [IS31FL3733](https://www.lumissil.com/assets/pdf/core/IS31FL3733_DS.pdf). They are reserved on this part. The reviewed firmware uses the default zero setting. Verify LED operation on the prototype.

Before connecting to the laptop, inspect the assembly and test for shorts. Use a current-limited fixture to check supply rails, boot, recovery, USB enumeration, sleep and wake current. Test every switch, chords, diode direction and every LED channel after fitting the modules.

## Reproduce the checks

Use KiCad 10.0.7 with its standard libraries and keep the shared libraries in the Framework folder. From this directory run the following commands with a writable temporary directory.

```sh
set -e
tmp=$(mktemp -d)
trap 'rm "$tmp"/*.rpt "$tmp"/matrix.xml 2>/dev/null || true
rmdir "$tmp"' EXIT
kicad-cli sch erc --exit-code-violations -o "$tmp/erc.rpt" PCB/Corne36-PCB.kicad_sch
kicad-cli pcb drc --refill-zones --schematic-parity --all-track-errors --severity-all -o "$tmp/pcb.rpt" PCB/Corne36-PCB.kicad_pcb
kicad-cli pcb drc --refill-zones --all-track-errors --severity-all -o "$tmp/plate.rpt" AluPlate/Corne36-AluPlate.kicad_pcb
cat "$tmp"/*.rpt
kicad-cli sch export netlist --format kicadxml -o "$tmp/matrix.xml" PCB/Corne36-PCB.kicad_sch
python3 Review/check_matrix.py "$tmp/matrix.xml"
```

The design derives from Axel Voitier’s HandyWork hardware and the Corne layout. See the [hardware licence](../../LICENSE-CERN-OHL-W-2.0.txt) and the [Corne licence notices](../Corne42/Licenses/).
