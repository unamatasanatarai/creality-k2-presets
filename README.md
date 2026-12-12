# Creality K2 Pro: Orca Slicer UGH presets

Custom Orca Slicer (2.3.x+) filament and process presets for the Creality K2 Pro with a 0.4 mm nozzle.

| Preset | Type | Use |
| --- | --- | --- |
| `UGH-HyperPLA-0.08-curved` + `UGH-HyperPLA-curved` | process + filament | Spheres, domes, arches in Hyper PLA |
| `UGH-PETG-0.10-curved` + `UGH-PETG-curved` | process + filament | Same geometry in PETG |
| `UGH-HyperPLA-0.12-balanced` + `UGH-HyperPLA-balanced` | process + filament | Curved shapes in Hyper PLA at about half the time of curved |
| `UGH-PETG-0.12-balanced` + `UGH-PETG-balanced` | process + filament | Curved shapes in PETG at about half the time of curved |
| `UGH-HyperPLA-0.16-standard` + `UGH-HyperPLA-standard` | process + filament | General-purpose 0.16 mm Hyper PLA |
| `UGH-PETG-0.16-standard` + `UGH-PETG-standard` | process + filament | General-purpose 0.16 mm PETG |
| `UGH-HyperPLA-0.16-standard-plus` + `UGH-HyperPLA-standard-plus` | process + filament | Standard with cleaner arches and less stringing |
| `UGH-PETG-0.16-standard-plus` + `UGH-PETG-standard-plus` | process + filament | Standard with cleaner arches and less stringing |

The tuning rationale and naming rules are in [AGENTS.md](AGENTS.md).

## Install

1. In Orca Slicer, go to **File → Import → Import Configs…** and select the JSON files you want from `filament/` and `process/` (multi-select works).
2. Select the **Creality K2 Pro 0.4 nozzle** printer, then pick a matching process and filament pair.

The `UGH-` presets inherit from the official K2 Pro system presets, so the Creality printer profile must be installed in Orca first.
