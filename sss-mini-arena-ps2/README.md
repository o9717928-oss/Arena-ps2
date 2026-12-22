# SSS Games — Mini Arena PS2 0.1

Homebrew 2D survival prototype for PlayStation 2 using PS2SDK, gsKit and libpad.

## Controls
- D-pad or left analog stick: move.
- Cross (X): short-range area attack.
- START: start; after Game Over, return to title.

## Gameplay
Survive enemies that chase the player. Defeated enemies award 5 points. The player starts with 5 health points.

## Build
Run `make` in the PS2DEV/PS2SDK environment. Output: `SSS_Mini_Arena.elf`.

## Validation
GitHub Actions compiles the ELF and packages it with this README and build metadata. A successful cross-compilation confirms the build output exists; actual boot and gameplay still require testing in PCSX2 and on physical PS2 hardware.
