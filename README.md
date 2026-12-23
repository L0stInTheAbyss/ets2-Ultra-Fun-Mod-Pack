# ETS2 Convoy Fun Pack

![banner](assets/banner.png)

[![Download](https://img.shields.io/badge/Download-v1.8-ff7a1a?style=for-the-badge&logo=github)](https://github.com/L0stInTheAbyss/ets2-Ultra-Fun-Mod-Pack/releases/latest)
[![ETS2](https://img.shields.io/badge/ETS2-1.62.x-1f6feb?style=flat-square)](#requirements)
[![Convoy](https://img.shields.io/badge/Convoy-ready-2ea043?style=flat-square)](#convoy-checklist)
[![License](https://img.shields.io/badge/license-MIT-ff7a1a?style=flat-square)](LICENSE)

A **single, Convoy-compatible mod pack** for Euro Truck Simulator 2 **1.62.x**:
fast calibrated trucks, no damage, no fuel/AdBlue, rich jobs, free bank loans
and no police fines. One `.scs` file for you **and** your buddy — no map or
session scripts, only definition data.

![features](assets/features.png)

---

## Features

| Module | What it does |
|---|---|
| **Fast Trucks** | All **203 engines** calibrated with **4× torque** → **0–100 km/h in ~5.7–6.1 s** solo (diesel; electric ~3–4 s). All **195 gearboxes** with differential ×0.8 and top gear ×0.8. Covers base trucks **and** DLC trucks: Volvo FH 2021/2024, Scania S 2024, MAN TGX 2020, DAF 2021/XD/XF Electric, Iveco S-Way, Renault E-Tech T. |
| **Top Speed** | **200 km/h cap** via `truck_speed_limit: 200`. Keep **Truck Speed Limiter ON** in *Options → Gameplay*. Without the limiter: 214–338 km/h depending on engine/gearbox. |
| **No Damage** | All 39 collision damage and wear values set to `0.0` (truck, trailer, cargo, side/roof, fixable + unfixable). Used-truck dealer offers spawn with 0 % wear. |
| **No Fuel** | `consumption_coef: 0.0` and `adblue_consumption: 0.0` on every engine — **0.0 L/100 km**, no AdBlue, tank stays full. |
| **Rich Jobs** | `revenue_per_km_base: 100000` + ×2 coefficients (≈**200,000 €/km** effective) + 100,000 € fixed. Cargo damage, abandonment, towing, refuel and charging costs are zero; late-delivery windows are huge. |
| **10x XP** | `exp_cargo_delivery: 10.0` (was 1.0/km), `exp_free_roam: 5.0`, `exp_road_discovery: 8.0`, parking bonuses x10, no XP loss for cargo damage. A 526 km job gives ~5,260 XP instead of 526. |
| **Bank** | Loans of **5 M / 25 M / 100 M / 400 M €** at **0 % interest** (520 weeks). |
| **No Police Fines** | All fines, speed-camera and patrol probabilities set to zero. |
| **Convoy-ready** | Definition overrides only (no map, no scripts). Identical `.scs` on both PCs = synchronized mod set. |

## Download

- **Latest release:** [Releases](https://github.com/L0stInTheAbyss/ets2-Ultra-Fun-Mod-Pack/releases/latest)
- **Main mod:** [`dist/ConvoyFunPack_v1.8.scs`](dist/ConvoyFunPack_v1.8.scs)
- **Buddy bundle:** [`dist/ConvoyFunPack_v1.8_Buddy.zip`](dist/ConvoyFunPack_v1.8_Buddy.zip)
  (contains the pack + optional single-feature mods + install notes)
- **Single-feature mods:** [`ConvoyFastTrucks_v1.8.scs`](dist/ConvoyFastTrucks_v1.8.scs),
  [`ConvoyNoDamage_v1.8.scs`](dist/ConvoyNoDamage_v1.8.scs),
  [`ConvoyRichMoney_v1.8.scs`](dist/ConvoyRichMoney_v1.8.scs)

> ⚠️ Use **either** `ConvoyFunPack` **or** the single-feature mods — not both.
> For Convoy, both players must have the same files enabled.

## Installation (both players)

1. **Close ETS2** completely.
2. Copy `ConvoyFunPack_v1.8.scs` to:
   ```
   Documents\Euro Truck Simulator 2\mod\
   ```
3. Start ETS2 → **Mod Manager**.
4. Disable old/overlapping mods (engines, damage, money, speed-limit, fuel, police mods).
5. Enable **Convoy Fun Pack (Fast / No Damage / Money)**.
6. **Apply** → load your profile → **restart ETS2 completely**.
7. *Options → Gameplay* → keep **Truck Speed Limiter ON** → top speed is exactly **200 km/h**.
8. Host starts a Convoy; your buddy joins.

> **Upgrading from v1.6/v1.7?** Remove the old `.scs`, copy `ConvoyFunPack_v1.8.scs`, enable it and restart.
> v1.7 fixed the invalid manifest + added DLC trucks. v1.8 adds **10x XP** and faster offer refresh.

## Convoy checklist

- [x] **Same `.scs` file and version** on both PCs (`v1.8`)
- [x] Only this mod pack enabled (or identical single-feature selection)
- [x] Both restarted the game after enabling
- [x] Same game version: **1.62.x**
- [x] No map/session mods in the pack → no Convoy desync scripts
- [ ] Optional: host sets Convoy speed limiter / traffic as desired
- [ ] Repair truck and trailer once after enabling No Damage (existing damage is kept)

## Requirements

- Windows 64-bit
- Euro Truck Simulator 2 **1.62.x** (built from 1.62.4.2 definitions)
- No DLC required for base trucks; DLC content is not modified
- No extra tools or scripts needed to use the `.scs`

## Tuning details

- **Acceleration** is based on a physics model of each engine (torque curve, `rpm_limit`,
  gearbox ratios, differential, automatic shift points, 8.5 t solo tractor).
  With 4× calibrated torque the model gives **5.7–6.1 s** for 0–100 km/h.
  With a loaded trailer it takes longer.
- **Top speed** is capped by `def/game_data.sii → truck_speed_limit: 200`.
  Gearing: differential ×0.8, top gear ×0.8. Without the limiter, the model tops out at
  214–338 km/h depending on engine and gearbox.
- Real in-game times may differ slightly from the simulation.
- **No manifest file** is used (v1.6 manifest caused a log error); the game loads the pack as a normal user mod.

## Version history

| Version | Highlights |
|---|---|
| **1.8** | 10x XP (delivery, discovery, parking, no damage XP penalty), faster offer refresh (cargo validity 60-180 min) |
| **1.7** | DLC truck engines + gearboxes added (203 engines / 195 gearboxes), invalid manifest removed |
| **1.6** | 4× calibrated torque, 0–100 ~6 s, 200 km/h cap, no fuel/AdBlue |
| 1.5 | 1.5× calibrated torque, 0–100 ~8 s, 200 km/h cap |
| 1.4 | 8× torque, top speed ~2× (cap 1000), salary base 100k €/km |
| 1.3 | No fuel/AdBlue, per-engine 10 s calibration, no damage, rich money, no police fines |
| 1.2 | Per-engine calibration for all 158 engines (0–100 ~10 s) |
| 1.1 | Uniform 2.5× torque |
| 1.0 | Initial pack: fast trucks, no damage, rich jobs |

See [CHANGELOG.md](CHANGELOG.md) for details.

## Build from source

The repository contains the **builder and calibration scripts**, not SCS game files.
Extract ETS2 `def.scs` with [sk-zk/Extractor](https://github.com/sk-zk/Extractor), then:

```powershell
$env:ETS2_DEF_DIR = "C:\path\to\game_defs\def"
python scripts\calibrate.py
python scripts\build_mods.py
```

Outputs are written to `dist/`. Full instructions: [docs/BUILD.md](docs/BUILD.md).

## Troubleshooting

- **Payout still looks vanilla / old prices?** A job's price is fixed when its offer is generated.
  Jobs and offers from an older save keep the old price. Load the newest save, then force a one-time
  economy reset: close ETS2, open `profiles\<id>\config_local.cfg`, set
  `uset g_force_economy_reset "1"`, start the game and load the profile. This repopulates the job board
  with the new prices (you are returned to your garage). Sleeping/waiting also expires old offers
  (validity is now 60-180 game minutes).
- **Still damaged / fuel used?** Old jobs and saves keep the damage/fuel already recorded. Repair the truck
  once; new damage and fuel consumption stay at 0.

- **Game says mod mounted but nothing changes?** Enable only `ConvoyFunPack_v1.8.scs`, restart ETS2, and check
  `Documents\Euro Truck Simulator 2\game.log.txt`: there should be **no** `manifest.sii` error.
- **Still damaged?** Existing damage is saved in your profile. Visit a service station and repair
  truck + trailer once; new damage stays at 0 %.
- **DLC truck?** v1.8 covers all current DLC trucks; v1.6 did not.
- **Convoy join fails?** Both players need the exact same v1.8 file and only this mod enabled.

## Notes & limitations

- ETS2 updates can rename or change defs; rebuild for a new game version.
- **Existing damage/wear is not reset** — repair once after enabling No Damage.
- Mods disable achievements.
- Speed limiter must be **ON** for exactly 200 km/h; without it trucks hit 214–338 km/h.
- Client mods/cheats can violate the game's terms of service. Back up your saves and use
  at your own risk.
- Not affiliated with SCS Software. Euro Truck Simulator 2 is a trademark of SCS Software.

## License

MIT for scripts, docs and generated assets — see [LICENSE](LICENSE) and
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). The `.scs` contains modified
configuration definitions derived from ETS2; no game content is distributed in this
repository beyond those def overrides in the release.

**Deutsch:** [README.de.md](README.de.md)
