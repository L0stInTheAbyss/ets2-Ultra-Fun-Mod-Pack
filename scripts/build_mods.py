#!/usr/bin/env python3
# Build Convoy-compatible ETS2 1.62 mods: Fast Trucks, No Damage, Rich Jobs
import re, codecs, shutil, zipfile, json, os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(os.environ.get("ETS2_DEF_DIR", str(ROOT / "game_defs" / "def")))
BUILD = ROOT / "build"
SHARE = ROOT / "dist"
MOD_INSTALL = Path(os.environ.get("ETS2_MOD_DIR", str(Path.home() / "Documents" / "Euro Truck Simulator 2" / "mod")))
VERSION = "1.8"
TORQUE_MULT = 2.5  # fallback if torque_calibration.json is missing
TORQUE_BOOST = 4.0  # 0-100 ~6.1s, top speed capped at 200
CAL_PATH = ROOT / "scripts" / "torque_calibration.json"
CAL = json.loads(CAL_PATH.read_text(encoding="utf-8")) if CAL_PATH.is_file() else {}
COMPAT = "1.62.*"
AUTHOR = "L0stInTheAbyss"

for d in (BUILD, SHARE):
    d.mkdir(parents=True, exist_ok=True)


def read_sii(p: Path):
    raw = p.read_bytes()
    bom = raw.startswith(codecs.BOM_UTF8)
    return raw.decode("utf-8-sig"), bom


def write_sii(build_dir: Path, rel: str, text: str, bom: bool, stats: dict, key: str):
    dst = build_dir / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes((codecs.BOM_UTF8 if bom else b"") + text.encode("utf-8"))
    stats[key] = stats.get(key, 0) + 1


def sub_key(text, key, value, required=1):
    pat = re.compile(r"^([ \t]*" + re.escape(key) + r"[ \t]*:[ \t]*)(\([^)\n]*\)|[^\s#]+)", re.M)
    text, n = pat.subn(lambda m: m.group(1) + str(value), text)
    if n < required:
        raise RuntimeError(f"key {key!r}: replaced {n}, expected >= {required}")
    return text, n


# ---------------------------------------------------------------------------
# 1) FAST TRUCKS
# ---------------------------------------------------------------------------
def build_fast(build_dir: Path, stats: dict):
    truck_root = SRC / "vehicle" / "truck"
    engines = trans = 0
    for p in truck_root.rglob("*.sii"):
        rel = p.relative_to(SRC)
        if "\\engine\\" in str(rel) and "accessory_engine_data" in p.read_text(encoding="utf-8", errors="ignore"):
            text, bom = read_sii(p)
            if not re.search(r"^\s*torque:", text, re.M):
                continue
            # per-engine calibrated torque (falls back to uniform multiplier)
            key = rel.as_posix()
            if key in CAL:
                final_torque = int(round(CAL[key]["torque"] * TORQUE_BOOST))
                text, n = re.subn(r"^([ \t]*torque[ \t]*:[ \t]*)([0-9.]+)",
                                  lambda m: m.group(1) + str(final_torque), text, flags=re.M)
            else:
                def tq(m):
                    return m.group(1) + f"{float(m.group(2)) * TORQUE_MULT:.0f}"
                text, n = re.subn(r"^([ \t]*torque[ \t]*:[ \t]*)([0-9.]+)", tq, text, flags=re.M)
            if n != 1:
                raise RuntimeError(f"torque in {rel}: {n}")
            # rpm_limit only for engines without torque_curve (safe)
            if re.search(r"^\s*rpm_limit\s*:", text, re.M) and not re.search(r"^\s*torque_curve\[\]\s*:", text, re.M):
                text, _ = sub_key(text, "rpm_limit", 3000)
                if re.search(r"^\s*rpm_limit_neutral\s*:", text, re.M):
                    text, _ = sub_key(text, "rpm_limit_neutral", 3000)
            # zero fuel + AdBlue consumption (consumption_coef default 1.0, adblue default 0.05)
            if re.search(r"^\s*consumption_coef\s*:", text, re.M):
                text, _ = sub_key(text, "consumption_coef", "0.0")
            else:
                text, n = re.subn(r"^([ \t]*volume[ \t]*:[ \t]*[0-9.]+[^\n]*)$",
                                  r"\1\n\tconsumption_coef: 0.0", text, count=1, flags=re.M)
                if n != 1:
                    # electric engines have no volume line -> insert after torque
                    text, n = re.subn(r"^([ \t]*torque[ \t]*:[ \t]*[0-9.]+[^\n]*)$",
                                      r"\1\n\tconsumption_coef: 0.0", text, count=1, flags=re.M)
                if n != 1:
                    raise RuntimeError(f"consumption_coef insert in {rel}: {n}")
            if re.search(r"^\s*adblue_consumption\s*:", text, re.M):
                text, _ = sub_key(text, "adblue_consumption", "0.0")
            else:
                text, n = re.subn(r"^([ \t]*consumption_coef[ \t]*:[ \t]*0\.0[^\n]*)$",
                                  r"\1\n\tadblue_consumption: 0.0", text, count=1, flags=re.M)
                if n != 1:
                    raise RuntimeError(f"adblue insert in {rel}: {n}")
            write_sii(build_dir, "def/" + str(rel).replace("\\", "/"), text, bom, stats, "engines")
            engines += 1
        elif "\\transmission\\" in str(rel) and "accessory_transmission_data" in p.read_text(encoding="utf-8", errors="ignore"):
            text, bom = read_sii(p)
            if not re.search(r"^\s*differential_ratio\s*:", text, re.M):
                continue
            # differential ratio x0.8
            def diff(m):
                return m.group(1) + f"{float(m.group(2)) * 0.8:.3f}"
            text, n = re.subn(r"^([ \t]*differential_ratio[ \t]*:[ \t]*)([0-9.]+)", diff, text, flags=re.M)
            if n != 1:
                raise RuntimeError(f"diff in {rel}: {n}")
            # top forward gear x0.8 (min 0.45)
            matches = list(re.finditer(r"^([ \t]*ratios_forward\[(\d+)\][ \t]*:[ \t]*)(-?[0-9.]+)", text, re.M))
            if matches:
                top = max(matches, key=lambda m: int(m.group(2)))
                old = float(top.group(3))
                new = max(0.45, old * 0.8)
                text = text[:top.start(3)] + f"{new:.3f}" + text[top.end(3):]
            write_sii(build_dir, "def/" + str(rel).replace("\\", "/"), text, bom, stats, "transmissions")
            trans += 1
    if engines < 150 or trans < 150:
        raise RuntimeError(f"too few files: engines={engines} transmissions={trans}")
    stats["engines"] = engines
    stats["transmissions"] = trans

    # global truck speed limit 500 (base has no key -> default 90)
    gd, bom = read_sii(SRC / "game_data.sii")
    if re.search(r"^\s*truck_speed_limit\s*:", gd, re.M):
        gd, _ = sub_key(gd, "truck_speed_limit", 200)
    else:
        gd, n = re.subn(r"^([ \t]*version[ \t]*:[ \t]*1[ \t]*)$",
                        r"\1\n\n\ttruck_speed_limit: 200", gd, count=1, flags=re.M)
        if n != 1:
            raise RuntimeError("game_data.sii: could not insert truck_speed_limit")
    write_sii(build_dir, "def/game_data.sii", gd, bom, stats, "game_data")


# ---------------------------------------------------------------------------
# 2) NO DAMAGE
# ---------------------------------------------------------------------------
def build_nodamage(build_dir: Path, stats: dict):
    # damage_data.sii: zero every numeric value
    text, bom = read_sii(SRC / "damage_data.sii")
    def zero(m):
        return m.group(1) + "0.0"
    text, n = re.subn(r"^([ \t]*[A-Za-z_][A-Za-z0-9_]*[ \t]*:[ \t]*)([0-9+-][0-9.eE+-]*)", zero, text, flags=re.M)
    if n < 25:
        raise RuntimeError(f"damage_data numeric fields: {n}")
    write_sii(build_dir, "def/damage_data.sii", text, bom, stats, "damage_fields")
    stats["damage_fields"] = n

    # used_vehicle_config.sii: used trucks at 0% wear
    uv = SRC / "used_vehicle_config.sii"
    if uv.is_file():
        text, bom = read_sii(uv)
        for key in ("truck_chassis_wear_unfixable_max", "truck_wheels_wear_unfixable_max",
                    "truck_engine_wear_unfixable_max", "truck_transmission_wear_unfixable_max",
                    "truck_cabin_wear_unfixable_max"):
            text, _ = sub_key(text, key, "0.0")
        # also zero any non-unfixable max that might be non-zero
        for key in ("truck_chassis_wear_max", "truck_wheels_wear_max", "truck_engine_wear_max",
                    "truck_transmission_wear_max", "truck_cabin_wear_max"):
            text, _ = sub_key(text, key, "0.0")
        write_sii(build_dir, "def/used_vehicle_config.sii", text, bom, stats, "used_vehicle_config")


# ---------------------------------------------------------------------------
# 3) RICH JOBS / MONEY
# ---------------------------------------------------------------------------
def build_money(build_dir: Path, stats: dict):
    text, bom = read_sii(SRC / "economy_data.sii")
    edits = [
        ("revenue_per_km_base", "100000"),
        ("fixed_revenue", "100000"),
        ("revenue_coef_per_km", "2.0"),
        ("cargo_market_revenue_coef_per_km", "2.0"),
        ("driver_revenue_coef_per_km", "2.0"),
        ("driver_cargo_market_revenue_coef_per_km", "2.0"),
        ("cargo_damage_cost", "0.0"),
        ("cargo_damage_cost_factor", "0.0"),
        ("abandoned_job_fine", "0"),
        ("tow_price_base", "0"),
        ("tow_price_factor", "0.0"),
        ("refuel_price_base", "0"),
        ("refuel_price_factor", "0.0"),
        ("recharge_price_base", "0"),
        ("recharge_price", "0.0"),
        ("fuel_cost_per_km", "(0.0, 0.0)"),
        ("driver_maintenance_cost", "(0.0, 0.0)"),
        ("late_delivery_max_overtime[0]", "100000"),
        ("late_delivery_max_overtime[1]", "100000"),
        ("late_delivery_max_overtime[2]", "100000"),
        # --- XP x10 (delivery, free roam, road discovery, parking) ---
        ("exp_cargo_delivery", "10.0"),
        ("exp_free_roam", "5.0"),
        ("exp_road_discovery", "8.0"),
        ("exp_park_bonus", "150"),
        ("exp_park_bonus_medium", "400"),
        ("exp_park_bonus_hard", "900"),
        ("exp_park_double_bonus", "200"),
        ("exp_park_double_bonus_medium", "600"),
        ("exp_park_double_bonus_hard", "1700"),
        ("exp_park_load_bonus", "150"),
        ("exp_damaged_cargo", "0"),
        ("exp_damaged_cargo_factor", "0.0"),
        # offers expire faster -> new prices appear sooner
        ("cargo_validity_min", "60"),
        ("cargo_validity_max", "180"),
    ]
    total = 0
    for key, val in edits:
        text, n = sub_key(text, key, val)
        total += n
    write_sii(build_dir, "def/economy_data.sii", text, bom, stats, "economy_keys")
    stats["economy_keys"] = total

    # bank_data.sii: huge 0% loans
    text, bom = read_sii(SRC / "bank_data.sii")
    amounts = {1: 5_000_000, 2: 25_000_000, 3: 100_000_000, 4: 400_000_000}
    for n, amount in amounts.items():
        pat = re.compile(r"(bank_loan_data[ \t]*:[ \t]*bank\.data\.loan" + str(n) + r"\s*\{(.*?)\})", re.S)
        m = pat.search(text)
        if not m:
            raise RuntimeError(f"loan {n} not found")
        body = m.group(2)
        body, _ = sub_key(body, "amount", str(amount))
        body, _ = sub_key(body, "interest_rate", "0.0")
        body, _ = sub_key(body, "duration", "520")
        text = text[:m.start(2)] + body + text[m.end(2):]
    write_sii(build_dir, "def/bank_data.sii", text, bom, stats, "bank_loans")
    stats["bank_loans"] = 4

    # police_data.sii: no fines, no speed camera / patrol penalties
    pol, bom = read_sii(SRC / "police_data.sii")
    for key, val in (("fine_factor_base", "0.0"), ("fine_factor_step", "0.0"),
                     ("fine_factor_limit", "0.0"), ("fine_amount_rounding", "1"),
                     ("fine_overspeed_step_multiplier", "1.0"),
                     ("fine_overspeed_multiplier_limit", "1.0")):
        pol, _ = sub_key(pol, key, val)
    for i in range(14):
        pol, _ = sub_key(pol, f"fine_amounts[{i}]", "0")
        pol, _ = sub_key(pol, f"offence_probabilty[{i}]", "0.0")
        pol, _ = sub_key(pol, f"offence_police_probabilty[{i}]", "0.0")
    write_sii(build_dir, "def/police_data.sii", pol, bom, stats, "police_data")


# ---------------------------------------------------------------------------
# manifest / description / zip
# ---------------------------------------------------------------------------
def manifest(unit, title, desc):
    return f"""SiiNunit
{{
mod_package : .{unit}
{{
\tpackage_version: "{VERSION}"

\tdisplay_name: "{title}"

\tauthor: "{AUTHOR}"

\tcategory[]: "other"

\tcompatible_versions[]: "{COMPAT}"

\tdescription_file: "description.txt"
}}
}}
"""


DESC_COMMON = """Gleiche Datei bei BEIDEN Spielern in:
  Dokumente\\Euro Truck Simulator 2\\mod\\

Im Spiel: Mod-Manager -> Mod aktivieren -> Spiel neu starten.
Convoy: Host startet die Sitzung, der Freund tritt bei.
Nur Def-Aenderungen (keine Map/Session) -> Convoy-kompatibel.
Mods deaktivieren Achievements; vorher Savegame-Backup empfohlen.
"""

DESC_FAST = """FAST TRUCKS (ETS2 1.62.x)
- 4x kalibriertes Drehmoment pro Motor (alle 203: Basis + DLC-Trucks) -> 0-100 km/h in ca. 6,1 s (Solo-Traktor)
- DLC-Trucks abgedeckt: Volvo FH 2021/2024, Scania S 2024, MAN TGX 2020, DAF 2021/XD/XF Electric, Iveco S-Way, Renault E-Tech T\n- 0-100 km/h: 5,7-6,1 s (Solo-Traktor, alle 203 Motoren)
- Mit beladenem Trailer dauert es laenger (Modell kennt nur Solo-Traktor als Referenz)
- Kein Spritverbrauch: consumption_coef 0.0 + adblue_consumption 0.0 bei allen 203 Motoren
- Alle 195 Getriebe: Achsuebersetzung x0.8 + hoechster Gang x0.8
- Motoren mit rpm_limit ohne Drehmomentkurve: rpm_limit auf 3000 angehoben
- Topspeed auf 200 km/h begrenzt (game_data.sii: truck_speed_limit 200) -> Speed Limiter in Optionen > Gameplay AN lassen!
- Ohne Speed Limiter: 214-338 km/h je nach Motor/Getriebe; mit Limiter exakt 200 km/h.
- Tacho kann bei sehr hohen Tempi nicht mehr mitkommen; Physik bleibt normal.
""" + DESC_COMMON

DESC_NODAMAGE = """NO DAMAGE (ETS2 1.62.x)
- Alle Kollisionsschaeden (Truck, Trailer, Cargo, Seite/Dach) = 0
- Aller Verschleiss (Motor, Getriebe, Reifen, fixbar + unfixbar) = 0
- Gebrauchte Trucks spawnen mit 0% Verschleiss
- Bereits vorhandener Schaden wird NICHT zurueckgesetzt: einmal reparieren, danach bleibt 0%.
""" + DESC_COMMON

DESC_MONEY = """RICH JOBS + 10x XP (ETS2 1.62.x)
- Job-Einnahmen: 100.000 EUR Basis pro km (statt 15) + 100.000 EUR Fixanteil (mit x2 Koeffizient effektiv ~200.000 EUR/km)
- Alle Frachtmarkt-/Quickjob-Koeffizienten verdoppelt
- 10x XP: Lieferung 10.0/km (statt 1.0), Freies Fahren 5.0/km, Strassenentdeckung 8.0/km, Park-Boni x10
- Kein XP-Abzug fuer Beschaedigung (exp_damaged_cargo 0)
- Keine Strafen/Kosten: Cargo-Schaden, Abbruch, Abschleppen, Tanken, Laden = 0
- Keine Polizei-Bussgelder/Blitzer/Bussgeldkamera (police_data.sii)
- Lieferfristen extrem grosszuegig
- Bank: Kredite 5 Mio / 25 Mio / 100 Mio / 400 Mio EUR bei 0% Zins (520 Wochen)
- WICHTIG: Job-Preis wird beim Erzeugen des Angebots fixiert. Alte offene Jobs behalten ihren alten Preis!
  Nach Mod-Aenderung einmal die Wirtschaft zuruecksetzen (g_force_economy_reset 1 in config_local.cfg)
  oder schlafen/Zeit vergehen lassen -> neue Angebote zeigen die neuen Preise.
""" + DESC_COMMON


def zip_mod(build_dir: Path, out_path: Path):
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(build_dir.rglob("*")):
            if p.is_file():
                zf.write(p, p.relative_to(build_dir).as_posix())
    return out_path


def main():
    if BUILD.exists():
        shutil.rmtree(BUILD)
    stats = {}

    # --- individual builds ---
    specs = [
        ("ConvoyFastTrucks", "convoy_fast_trucks", "Convoy Fast Trucks", DESC_FAST, build_fast),
        ("ConvoyNoDamage", "convoy_no_damage", "Convoy No Damage", DESC_NODAMAGE, build_nodamage),
        ("ConvoyRichMoney", "convoy_rich_money", "Convoy Rich Jobs (Money + 10x XP)", DESC_MONEY, build_money),
    ]
    made = []
    for folder, unit, title, desc, builder in specs:
        b = BUILD / folder
        b.mkdir(parents=True, exist_ok=True)
        builder(b, stats)
        (b / "description.txt").write_text(desc, encoding="utf-8")
        out = SHARE / f"{folder}_v{VERSION}.scs"
        zip_mod(b, out)
        made.append(out)

    # --- combined build ---
    combo = BUILD / "ConvoyFunPack"
    combo.mkdir(parents=True, exist_ok=True)
    for folder, *_ in specs:
        src = BUILD / folder
        for p in src.rglob("*"):
            if p.is_file() and p.name not in ("manifest.sii", "description.txt"):
                dst = combo / p.relative_to(src)
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(p, dst)
    combo_desc = (f"CONVOY FUN PACK v{VERSION} - Fast Trucks + No Damage + Rich Jobs\n\n"
                  + DESC_FAST + "\n" + DESC_NODAMAGE + "\n" + DESC_MONEY)
    (combo / "description.txt").write_text(combo_desc, encoding="utf-8")
    combo_out = SHARE / f"ConvoyFunPack_v{VERSION}.scs"
    zip_mod(combo, combo_out)
    made.append(combo_out)

    # --- install combined mod + share copy ---
    MOD_INSTALL.mkdir(parents=True, exist_ok=True)
    shutil.copy2(combo_out, MOD_INSTALL / combo_out.name)
    (SHARE / "README_Convoy.txt").write_text(combo_desc, encoding="utf-8")

    print("Stats:", stats)
    for f in made:
        print(f"{f.name}: {f.stat().st_size/1024:.1f} KB")
    print("Installed:", MOD_INSTALL / combo_out.name)


if __name__ == "__main__":
    main()
