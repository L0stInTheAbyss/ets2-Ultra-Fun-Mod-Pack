# Build from source

The mod is built from the **definitions of your own ETS2 installation**. Game files are
not included in this repository.

## Requirements

- Euro Truck Simulator 2 **1.62.x** installed
- Python 3.11+ (standard library only)
- [sk-zk/Extractor](https://github.com/sk-zk/Extractor) release for Windows x64
  (GPL-2.0, used as a separate tool)

## 1. Extract the game definitions

Locate `def.scs` in your ETS2 installation, e.g.:

```
D:\SteamLibrary\steamapps\common\Euro Truck Simulator 2\def.scs
```

Extract only `/def` from base and from the truck DLCs (the builder also handles DLC trucks):

```powershell
extractor.exe "D:\...\Euro Truck Simulator 2\def.scs" -d game_defs -p=/def -q
foreach ($d in Get-ChildItem "D:\...\Euro Truck Simulator 2\dlc_*.scs") {
  extractor.exe $d.FullName -d game_defs -f='*def/vehicle/truck/*/engine/*,*def/vehicle/truck/*/transmission/*' -q
}
```

After extraction the definitions are at:

```
game_defs\def\vehicle\truck\...
game_defs\def\damage_data.sii
game_defs\def\economy_data.sii
...
```

## 2. Calibrate torque (optional, only if you change the target)

```powershell
python scripts\calibrate.py
```

This reads each engine's torque curve, `rpm_limit`, shift points and the truck's reference
gearbox, then solves a per-engine torque multiplier so the simulated solo tractor does
0–100 km/h in 10.0 s. Result: `scripts/torque_calibration.json`.

The checked-in calibration JSON is the one used for the release and does not change
unless you run this step for a different game version.

## 3. Build the mods

```powershell
$env:ETS2_DEF_DIR = "C:\path\to\game_defs\def"     # optional if game_defs/def exists
$env:ETS2_MOD_DIR = "C:\path\to\mod"               # optional; defaults to Documents\Euro Truck Simulator 2\mod
python scripts\build_mods.py
```

The builder reads `scripts/torque_calibration.json` and applies:

| File | Change |
|---|---|
| `def/vehicle/truck/*/engine/*.sii` | `torque` = calibrated torque × `TORQUE_BOOST` (4.0), `rpm_limit` 3000 for non-curve engines, `consumption_coef: 0.0`, `adblue_consumption: 0.0` |
| `def/vehicle/truck/*/transmission/*.sii` | `differential_ratio` ×0.8, top forward gear ×0.8 |
| `def/damage_data.sii` | all numeric damage/wear values `0.0` |
| `def/used_vehicle_config.sii` | used-truck wear max `0.0` |
| `def/economy_data.sii` | `revenue_per_km_base: 100000`, ×2 revenue coefficients, zero costs/fines, large delivery windows |
| `def/bank_data.sii` | loans 5 M / 25 M / 100 M / 400 M €, 0 % interest, 520 weeks |
| `def/police_data.sii` | all fines and offence probabilities `0.0` |
| `def/game_data.sii` | `truck_speed_limit: 200` |

Outputs in `dist/`:

```
ConvoyFunPack_v1.7.scs          (all features)
ConvoyFastTrucks_v1.7.scs       (engines + gearboxes + speed limit + fuel)
ConvoyNoDamage_v1.7.scs         (damage + used trucks)
ConvoyRichMoney_v1.7.scs        (economy + bank + police)
README_Convoy.txt
```

## Tunables

In `scripts/build_mods.py`:

- `TORQUE_BOOST = 4.0` — multiplier on top of the 10 s calibration (4.0 → ~6 s)
- `VERSION = "1.7"` — bump for a new release
- Differential factor `0.8` and top-gear factor `0.8` in `build_fast`
- `truck_speed_limit` value `200`

## Notes

- Calibration is a physics simulation (8.5 t solo tractor, reference 12-speed gearbox,
  automatic shift points, drag and rolling resistance). In-game times can differ slightly.
- Do not redistribute extracted game files. Only the generated `.scs` and scripts belong
  in this repository.
