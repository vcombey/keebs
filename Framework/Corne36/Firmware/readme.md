# HandyWork Corne36 prototype firmware

This is a QMK target for the 36-key board with five columns per hand. It retains the Corne42 pin order and unused matrix positions. Bootmagic is on Q (row 0, column 1). The USB identifiers and manufacturer string come from the parent prototype. Verify the identifiers before distribution.

## Build

Use [Axel Voitier’s QMK tree](https://github.com/AxelVoitier/qmk_firmware/tree/6c8852ebb00a7d3a02040e29363ce7779627125a) at the linked commit with its submodules. Copy this directory into a clean QMK checkout as `keyboards/handywork/corne36`. From the QMK root, run `make handywork/corne36:default`. The [recorded build](../Review/firmware-build.json) used QMK CLI 1.1.8, Python 3.13 and Arm GNU 14.2.rel1. Its UF2 payload was checked against the compiled ELF. The firmware has not been flashed or tested on hardware.

## Default layout

The base layer uses QWERTY with quote to the right of L. Thumb keys run left to right.

| Tap | Escape | Space | Tab | Enter | Backspace | Delete |
|---|---|---|---|---|---|---|
| Hold | GUI | Symbols and navigation | Control | Shift | Numbers and navigation | Function and lighting |

See [all four layers](keymaps/default/keymap.json). Lighting starts off with a default value of 48. Hold Delete and use Z, X, C, V or B for toggle, previous mode, next mode, dim or brighten. The firmware gates the LED driver on GP29 when SLEEP# on GP0 is low or USB is suspended. Verify both sleep causes independently, their overlap, wake behavior and total current on a prototype.
