#!/usr/bin/env python3
"""Calibrate per-engine torque so each truck model (solo tractor) does 0-100 km/h in ~10 s."""
import re, json, math, os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(os.environ.get("ETS2_DEF_DIR", str(ROOT / "game_defs" / "def")))
OUT = ROOT / "scripts" / "torque_calibration.json"
TARGET = 10.0
MASS = 8500.0          # solo tractor + driver, kg
R_WHEEL = 0.505        # m
ETA = 0.92
CDA = 6.0
CRR = 0.007
SHIFT_TIME = 0.45
G = 9.81


def parse_sii(text):
    def f(key, default=None):
        m = re.search(r"^\s*" + re.escape(key) + r"\s*:\s*([^\s#]+)", text, re.M)
        return m.group(1) if m else default
    def num(key, default=None):
        v = f(key)
        try:
            return float(v)
        except Exception:
            return default
    return f, num


def load_engine(path):
    text = path.read_text(encoding="utf-8", errors="ignore")
    f, num = parse_sii(text)
    torque = num("torque")
    if torque is None:
        return None
    rpm_limit = num("rpm_limit")
    rpm_idle = num("rpm_idle", 500.0)
    curve = []
    for m in re.finditer(r"^\s*torque_curve\[\]\s*:\s*\(([0-9.]+)\s*,\s*([0-9.]+)\)", text, re.M):
        curve.append((float(m.group(1)), float(m.group(2))))
    curve.sort()
    m = re.search(r"^\s*rpm_range_high_gear\s*:\s*\(([0-9.]+)\s*,\s*([0-9.]+)\)", text, re.M)
    shift_rpm = float(m.group(2)) if m else 1400.0
    # final values after our mod: rpm-only engines get rpm_limit 3000
    if rpm_limit is not None and not curve:
        rpm_limit = max(rpm_limit, 3000.0)
    if rpm_limit is None and curve:
        rpm_limit = curve[-1][0]
    if rpm_limit is None:
        rpm_limit = 2500.0
    return {
        "torque": torque, "curve": curve, "rpm_limit": rpm_limit,
        "rpm_idle": rpm_idle, "shift_rpm": min(shift_rpm, rpm_limit),
    }


def transmission_for(truck_dir):
    td = truck_dir / "transmission"
    names = [p.name for p in td.glob("*.sii")]
    for pref in ("12_speed.sii", "grs905.sii", "zf_12as2330td.sii", "at2612f.sii"):
        if pref in names:
            p = td / pref
            break
    else:
        cand = [p for p in td.glob("*.sii") if "allison" not in p.name.lower()]
        p = sorted(cand)[0] if cand else sorted(td.glob("*.sii"))[0]
    text = p.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r"^\s*differential_ratio\s*:\s*([0-9.]+)", text, re.M)
    diff = float(m.group(1)) * 0.8
    ratios = [float(x) for x in re.findall(r"^\s*ratios_forward\[\d+\]\s*:\s*(-?[0-9.]+)", text, re.M)]
    ratios[-1] = max(0.45, ratios[-1] * 0.8)
    return p.name, diff, ratios


def torque_at(eng, rpm, mult):
    curve = eng["curve"]
    if not curve:
        return eng["torque"] * mult
    if rpm <= curve[0][0]:
        return eng["torque"] * mult * curve[0][1]
    for (r1, f1), (r2, f2) in zip(curve, curve[1:]):
        if rpm <= r2:
            t = (rpm - r1) / (r2 - r1) if r2 > r1 else 0.0
            return eng["torque"] * mult * (f1 + (f2 - f1) * t)
    return 0.0


def simulate(eng, diff, ratios, mult, dt=0.01):
    v = 0.0
    t = 0.0
    gear = 0
    shift_timer = 0.0
    idle = eng["rpm_idle"]
    shift_rpm = max(eng["shift_rpm"], idle + 200)
    max_rpm = eng["rpm_limit"]
    while v < 100 / 3.6 and t < 90:
        if shift_timer > 0:
            shift_timer -= dt
            t += dt
            # rolling/aero drag while coasting during shift
            a = -(0.5 * 1.2 * CDA * v * v + CRR * MASS * G) / MASS
            v = max(0.0, v + a * dt)
            continue
        rpm = v / R_WHEEL * ratios[gear] * diff * 60 / (2 * math.pi)
        if rpm >= shift_rpm and gear < len(ratios) - 1:
            gear += 1
            shift_timer = SHIFT_TIME
            continue
        rpm_eff = max(rpm, idle)
        if rpm_eff > max_rpm:
            rpm_eff = max_rpm
        T = torque_at(eng, rpm_eff, mult)
        F = T * ratios[gear] * diff * ETA / R_WHEEL
        F -= 0.5 * 1.2 * CDA * v * v + CRR * MASS * G
        a = max(0.0, F / MASS)
        v += a * dt
        t += dt
    return t


def calibrate(eng, diff, ratios):
    lo, hi = 0.2, 40.0
    for _ in range(45):
        mid = (lo + hi) / 2
        t = simulate(eng, diff, ratios, mid)
        if t > TARGET:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def main():
    base = SRC / "vehicle" / "truck"
    cal = {}
    rows = []
    for truck_dir in sorted([p for p in base.iterdir() if p.is_dir()]):
        tname, diff, ratios = transmission_for(truck_dir)
        for ep in sorted((truck_dir / "engine").glob("*.sii")):
            eng = load_engine(ep)
            if not eng:
                continue
            mult = calibrate(eng, diff, ratios)
            final = round(eng["torque"] * mult)
            key = ep.relative_to(SRC).as_posix()
            cal[key] = {"torque": final, "mult": round(mult, 3), "base": eng["torque"],
                        "rpm_limit": eng["rpm_limit"], "curve": bool(eng["curve"]),
                        "shift_rpm": eng["shift_rpm"]}
            rows.append((truck_dir.name, ep.stem, eng["torque"], mult, final, eng["rpm_limit"], bool(eng["curve"])))
    OUT.write_text(json.dumps(cal, indent=1), encoding="utf-8")
    mults = [r[3] for r in rows]
    print(f"engines={len(rows)} mult min={min(mults):.2f} max={max(mults):.2f} median={sorted(mults)[len(mults)//2]:.2f}")
    print("truck               engine          base    mult   final  rpm  curve")
    for r in rows[:25]:
        print(f"{r[0]:18s} {r[1]:15s} {r[2]:6.0f} {r[3]:6.2f} {r[4]:7d} {r[5]:5.0f} {r[6]}")
    # verify simulated times at final torque
    times = []
    for truck_dir in sorted([p for p in base.iterdir() if p.is_dir()]):
        tname, diff, ratios = transmission_for(truck_dir)
        for ep in sorted((truck_dir / "engine").glob("*.sii")):
            eng = load_engine(ep)
            if not eng:
                continue
            key = ep.relative_to(SRC).as_posix()
            mult = cal[key]["torque"] / eng["torque"]
            times.append(simulate(eng, diff, ratios, mult))
    print(f"sim 0-100: min={min(times):.2f}s max={max(times):.2f}s avg={sum(times)/len(times):.2f}s")
    print("saved", OUT)


if __name__ == "__main__":
    main()
