# Changelog

## 1.8 - 2026-12-23

- **10x XP**: `exp_cargo_delivery` 10.0/km (instead of 1.0), `exp_free_roam` 5.0, `exp_road_discovery` 8.0,
  parking bonuses x10, `exp_damaged_cargo` 0 / factor 0.0 (no XP loss for cargo damage)
- Job offer validity lowered to 60-180 game minutes -> stale offers expire and new prices appear sooner
- Note: job payout is fixed when an offer is generated; old jobs/offers keep the old price.
  Use `g_force_economy_reset "1"` in `config_local.cfg` (or sleep) once to repopulate the job board.
- Everything from v1.7 unchanged (203 engines / 195 gearboxes, no fuel, no damage, bank loans, no fines, 200 km/h cap)


## 1.7 — 2026-12-23

- **DLC trucks added**: Volvo FH 2021/2024, Scania S 2024, MAN TGX 2020, DAF 2021/XD/XF Electric, Iveco S-Way, Renault E-Tech T
- 203 engines and 195 gearboxes now modified (base + DLC)
- Fixed: removed invalid `manifest.sii` that produced `The unit name ... is in wrong format` in `game.log.txt`
- No fuel/AdBlue, no damage, rich jobs, bank loans, no police fines unchanged
- 4× calibrated torque, 0–100 km/h ~5.7–6.1 s, 200 km/h cap

## 1.6 — 2026-12-23

- Torque raised to **4× calibrated** on all 158 engines
- 0–100 km/h: **5.7–6.1 s** solo (simulated)
- Top speed remains capped at **200 km/h** (`truck_speed_limit: 200`)
- Without speed limiter: 214–338 km/h depending on engine/gearbox
- No fuel/AdBlue, no damage, 100k €/km base salary (×2 coefficients), bank loans, no police fines unchanged

## 1.5 — 2026-12-23

- Torque set to 1.5× calibrated → 0–100 km/h ~8.1–8.2 s (half acceleration of v1.4)
- Top speed capped at 200 km/h
- Gearing back to differential ×0.8, top gear ×0.8

## 1.4 — 2026-12-23

- Salary base raised to 100,000 €/km (≈200,000 €/km with ×2 coefficients)
- 8× calibrated torque, differential ×0.4, speed limit 1000 km/h
- Top speed ~2× v1.3 (409–529 km/h in simulation), 0–100 km/h ~4 s

## 1.3 — 2026-12-23

- No fuel and no AdBlue consumption (`consumption_coef: 0.0`, `adblue_consumption: 0.0`) on all 158 engines
- No fuel/AdBlue values verified on every engine

## 1.2 — 2026-12-23

- Per-engine torque calibration for all 158 engines / 17 truck models
- Simulated 0–100 km/h: 10.0 s solo for every engine (reference 12-speed gearbox)
- Multipliers 1.64×–4.69×; final torque 5,469–8,180 Nm

## 1.1 — 2026-12-22

- Uniform 2.5× torque, target ~10 s 0–100 km/h
- No fuel cost / no police fines / no damage / rich jobs merged into one pack
- Unified speed limit 500 km/h

## 1.0 — 2026-12-22

- Initial Convoy Fun Pack: fast engines, no damage, rich jobs, bank loans, no police fines
- Built from ETS2 1.62.4.2 definitions
