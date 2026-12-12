#!/usr/bin/env python3
"""Check UGH presets against the rules in AGENTS.md.

Usage: python3 scripts/validate.py   (exit code 1 on any error)
Tuning rules are enforced for -curved presets; other presets get warnings.
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

BASES = {
    ("filament", "PLA"): "Hyper PLA @K2 Pro-all",
    ("filament", "PETG"): "CR-PETG @K2 Pro-all",
    ("process", "PLA"): "0.08mm SuperDetail @Creality K2 Pro 0.4 nozzle",
    ("process", "PETG"): "0.12mm Detail @Creality K2 Pro 0.4 nozzle",
}
ID_KEY = {"filament": "filament_settings_id", "process": "print_settings_id"}

errors, warnings = [], []


def first(v):
    return v[0] if isinstance(v, list) else v


def check(kind, path):
    rel = path.relative_to(ROOT)
    try:
        d = json.loads(path.read_text())
    except json.JSONDecodeError as e:
        errors.append(f"{rel}: invalid JSON: {e}")
        return
    name = d.get("name", "")
    err = lambda msg: errors.append(f"{rel}: {msg}")

    if name != path.stem:
        err(f"name {name!r} does not match filename")
    if first(d.get(ID_KEY[kind])) != name:
        err(f"{ID_KEY[kind]} does not match name")
    if "@" in name:
        err("name must not carry a printer signature")
    printers = d.get("compatible_printers") or []
    if "Creality K2 Pro 0.4 nozzle" not in printers:
        err("compatible_printers is missing 'Creality K2 Pro 0.4 nozzle'")

    if not name.startswith("UGH-"):
        err("name must start with UGH-")
        return

    # Tuning standards in AGENTS.md apply to the -curved presets; other
    # presets only get naming checks and warnings.
    curved = name.endswith("-curved")
    strict = err if curved else (lambda msg: warnings.append(f"{rel}: {msg}"))
    material = "PETG" if "PETG" in name else "PLA"

    if not d.get("inherits"):
        strict("standalone preset (does not inherit from a K2 Pro system base)")
    elif curved and d.get("inherits") != BASES[(kind, material)]:
        err(f"inherits {d.get('inherits')!r}, expected {BASES[(kind, material)]!r}")

    if kind == "process":
        if f"-{d.get('layer_height')}-" not in f"-{name.split('-', 2)[2]}":
            err(f"layer_height {d.get('layer_height')} not reflected in name")
        want_lh = "0.10" if material == "PETG" else "0.08"
        if curved and d.get("layer_height") != want_lh:
            warnings.append(f"{rel}: layer_height {d.get('layer_height')} differs from standard {want_lh}")
    else:
        if first(d.get("during_print_exhaust_fan_speed", "0")) != "0" and first(d.get("activate_air_filtration", "0")) != "1":
            strict("exhaust fan speed set but activate_air_filtration is off (fan never runs)")
        if first(d.get("enable_pressure_advance", "0")) != "1":
            strict("pressure advance is disabled")


for kind in ("filament", "process"):
    for p in sorted((ROOT / kind).glob("*.json")):
        check(kind, p)

for w in warnings:
    print(f"warning: {w}")
for e in errors:
    print(f"error: {e}")
print(f"{len(errors)} error(s), {len(warnings)} warning(s)")
sys.exit(1 if errors else 0)
