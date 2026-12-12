# Orca Slicer Preset & Naming Rules

## Hardware & Environment
- **Printer:** Creality K2 Pro (0.4 mm nozzle)
- **Slicer:** Orca Slicer (`2.3.x+`)

## Naming Convention
- **Process Profiles:** `UGH-<FILAMENTTYPE>-<size>-<desc>`
  - Example: `UGH-HyperPLA-0.08-curved`, `UGH-PETG-0.10-curved`
- **Filament Profiles:** `UGH-<FILAMENTTYPE>-<desc>`
  - Example: `UGH-HyperPLA-curved`, `UGH-PETG-curved`
- **Constraints:**
  - Always prefix custom preset names and JSON filenames with `UGH-`.
  - Never append printer signatures (e.g., `@K2-Pro`, `@Creality K2 Pro 0.4 nozzle`) to preset names or filenames.

## Inheritance & Compatibility
- Keep `"compatible_printers": ["Creality K2 Pro 0.4 nozzle"]` (plus `0.6`/`0.8` for PLA filaments where applicable).
- Inherit from official K2 Pro system bases so machine-specific G-code and defaults stay intact:
  - PLA Filament: `"inherits": "Hyper PLA @K2 Pro-all"`
  - PETG Filament: `"inherits": "CR-PETG @K2 Pro-all"`
  - PLA Process: `"inherits": "0.08mm SuperDetail @Creality K2 Pro 0.4 nozzle"`
  - PETG Process: `"inherits": "0.12mm Detail @Creality K2 Pro 0.4 nozzle"`

## Tuning Standards for Spheres, Domes & Rounded Arches
- **Geometry & Seams:**
  - `layer_height`: `0.08` mm (PLA) / `0.10` mm (PETG); `initial_layer_print_height`: `0.20` mm.
  - `wall_generator`: `"arachne"`, `wall_loops`: `4`, `wall_sequence`: `"inner wall/outer wall"`.
  - `seam_position`: `"aligned"`, `seam_slope_type`: `"all"` (Scarf Joint enabled across outer and inner walls).
  - `sparse_infill_pattern`: `"gyroid"` at `15%`; `top_shell_layers`: `7–8` (`0.8` mm min thickness).
  - `support_type`: `"tree(auto)"`, `support_style`: `"organic"`, `support_on_build_plate_only`: `"1"`.
- **Speed & Cooling:**
  - Conservative outer wall speeds (`45–55` mm/s) and accelerations (`1800–2000` mm/s²), with progressive overhang slowdown (`40/25/15/10` mm/s for PLA; `30/20/12/8` mm/s for PETG).
  - Enable `pressure_advance` (`0.03` PLA, `0.07` PETG) and `slowdown_for_curled_perimeters`.
  - Keep chamber exhaust active (`40–50%`, with `activate_air_filtration`: `"1"` — otherwise Orca never sends the exhaust fan command) and auxiliary side fan low (`0–30%`) to prevent heat soak and directional overhang warping.

## Deliverable Format
- When generating or updating presets, write complete, ready-to-import JSON files into `filament/` and `process/`—never partial diffs. No zip; the user imports the JSONs directly.
- Before delivering, verify every changed preset:
  - Valid JSON, complete file (not a diff).
  - `name` == filename (without `.json`) == `print_settings_id` / `filament_settings_id`.
  - Name starts with `UGH-`, has no `@` printer suffix; process names contain the real `layer_height`.
  - `compatible_printers` includes `Creality K2 Pro 0.4 nozzle`.
  - If `during_print_exhaust_fan_speed` > 0, `activate_air_filtration` is `"1"`.
  - Retraction/wipe/z-hop set to `nil` inherit from the printer profile (`Creality K2 Pro 0.4 nozzle - Copy.json`) — check its values before overriding.
