# Corne36 for Framework Laptop 16

This placement study adapts the [42-key Corne](../Corne42/README.md) to five columns per hand. The six thumb keys move with their respective halves. Each half rotates 12° in the plane of the PCB. The original 20.30 mm column pitch and 19.05 mm row pitch are preserved within each half.

![KiCad top view with 36 One Key Modules](Review/Corne36-modules.png)

Print the [A4 layout](Review/Corne36-plan-A4.pdf) in landscape at 100% and check that the scale bar measures 50 mm. The labels show the tap assignments from the QWERTY trial. The render shows the modules without the top plate or laptop chassis.

## Review files

- [KiCad PCB](PCB/Corne36-PCB.kicad_pcb) and [aluminium plate](AluPlate/Corne36-AluPlate.kicad_pcb), using the shared footprint libraries under Framework.
- [Bare PCB, top](Review/Corne36-dessus.png) and [bare PCB, underside](Review/Corne36-dessous.png).
- [Placement measurements](Review/geometry.json), [PCB design rule report](Review/DRC-PCB.json) and [plate design rule report](Review/DRC-AluPlate.json).

The PCB and plate have 36 matching centers. The narrowest nominal aluminium web between adjacent key openings is 2.45 mm. The KiCad 10.0.7 plate check reported no violations. The PCB check reported **138 missing connections and 70 warnings** after removal of the old matrix routing.

**Placement review only.** A 36-key schematic, completed routing, matching firmware and physical checks of seating, clearance and fit are still needed before fabrication. The electrical and firmware results in the Corne42 folder apply only to the 42-key design.

The design derives from Axel Voitier’s HandyWork hardware and the Corne layout. See the [hardware licence](../../LICENSE-CERN-OHL-W-2.0.txt) and the [Corne licence notices](../Corne42/Licenses/).
