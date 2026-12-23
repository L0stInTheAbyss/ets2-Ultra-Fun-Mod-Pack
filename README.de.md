# ETS2 Convoy Fun Pack

![Banner](assets/banner.png)

[![Download](https://img.shields.io/badge/Download-v1.8-ff7a1a?style=for-the-badge&logo=github)](https://github.com/L0stInTheAbyss/ets2-Ultra-Fun-Mod-Pack/releases/latest)

Ein **einziges, Convoy-kompatibles Mod-Pack** für Euro Truck Simulator 2 **1.62.x**:
schnelle Trucks, kein Schaden, kein Sprit, viel Geld, 0-%-Kredite und keine
Polizeibußgelder. Eine `.scs` für dich **und** deinen Buddy — nur Definitionsdaten,
keine Map- oder Session-Skripte.

![Features](assets/features.png)

## Enthalten

| Modul | Wirkung |
|---|---|
| **Fast Trucks** | Alle **203 Motoren** mit **4× kalibriertem Drehmoment** → **0–100 km/h in ~5,7–6,1 s** solo. Alle **195 Getriebe**: Achse ×0,8, höchster Gang ×0,8. Inklusive DLC-Trucks (Volvo FH 2021/2024, Scania S 2024, MAN TGX 2020, DAF 2021/XD/XF Electric, Iveco S-Way, Renault E-Tech T). |
| **Topspeed** | **200 km/h** per `truck_speed_limit: 200`. Dafür den **Truck Speed Limiter** in *Optionen → Gameplay* **AN** lassen. Ohne Limiter 214–338 km/h. |
| **Kein Schaden** | Alle 39 Schadens-/Verschleißwerte = `0.0`; Gebrauchtwagen mit 0 % Wear. |
| **Kein Sprit** | `consumption_coef: 0.0` + `adblue_consumption: 0.0` bei allen Motoren. |
| **Reiches Geld** | Basis **100.000 €/km** + ×2 Koeffizient (≈ **200.000 €/km** effektiv) + 100.000 € fix; keine Kosten; Bankkredite 5/25/100/400 Mio € bei **0 % Zins**; keine Polizeibußgelder. |
| **10x XP** | `exp_cargo_delivery: 10.0` (statt 1,0/km), `exp_free_roam: 5.0`, `exp_road_discovery: 8.0`, Park-Boni x10, kein XP-Abzug bei Schaden. Ein 526-km-Job gibt ~5.260 EP statt 526. |
| **Convoy** | Nur Def-Änderungen. Gleiche `.scs` bei beiden Spielern = synchroner Mod-Satz. |

## Download

- **Release:** [Releases](https://github.com/L0stInTheAbyss/ets2-Ultra-Fun-Mod-Pack/releases/latest)
- **Hauptmod:** [`dist/ConvoyFunPack_v1.8.scs`](dist/ConvoyFunPack_v1.8.scs)
- **Buddy-Paket:** [`dist/ConvoyFunPack_v1.8_Buddy.zip`](dist/ConvoyFunPack_v1.8_Buddy.zip)

## Installation (beide Spieler)

1. ETS2 komplett schließen.
2. `ConvoyFunPack_v1.8.scs` nach `Dokumente\Euro Truck Simulator 2\mod\` kopieren.
3. ETS2 starten → **Mod-Manager**.
4. Alte/überschneidende Mods deaktivieren, **Convoy Fun Pack** aktivieren.
5. **Übernehmen** → Profil laden → **Spiel neu starten**.
6. **Truck Speed Limiter AN** lassen → maximal 200 km/h.
7. Host startet Convoy, Buddy tritt bei.

## Convoy-Checkliste

- [x] Gleiche `.scs` und Version (`v1.8`) bei beiden
- [x] Nur dieses Pack aktiv (oder identische Einzelmods)
- [x] Beide nach dem Aktivieren neu gestartet
- [x] Gleiche Spielversion **1.62.x**
- [x] Einmal reparieren nach dem Aktivieren (bestehender Schaden bleibt sonst)

## Fehlerbehebung

- **Vergütung sieht noch wie Vanilla aus?** Der Preis eines Jobs wird beim Erzeugen des Angebots fixiert.
  Alte Jobs/Angebote aus einem früheren Save behalten den alten Preis. Neuestes Save laden, dann einmal
  Wirtschaft zurücksetzen: ETS2 schließen, in `profiles\<id>\config_local.cfg`
  `uset g_force_economy_reset "1"` setzen, Spiel starten und Profil laden. Danach ist der Frachtmarkt
  mit neuen Preisen gefüllt (du landest in deiner Garage). Schlafen/Zeit vergehen lassen erledigt das
  ebenfalls (Angebote sind jetzt 60-180 Spielminuten gültig).
- **Trotzdem Schaden / Sprit verbraucht?** Alte Jobs/Saves behalten bereits eingetragenen Schaden und
  Verbrauch. Truck einmal reparieren; neuer Schaden/Verbrauch bleibt bei 0.

- **Mod geladen, aber keine Wirkung?** Nur `ConvoyFunPack_v1.8.scs` aktivieren, Spiel neu starten und in
  `Dokumente\Euro Truck Simulator 2\game.log.txt` prüfen: kein `manifest.sii`-Fehler mehr.
- **Trotzdem Schaden?** Bereits vorhandener Schaden steckt im Save: einmal in der Werkstatt Truck + Trailer
  reparieren, danach bleibt neuer Schaden bei 0 %.
- **DLC-Truck?** Ab v1.8 sind alle aktuellen DLC-Trucks dabei.
- **Convoy-Beitritt klappt nicht?** Beide brauchen exakt dieselbe v1.8-Datei und nur diese Mod.

## Hinweise

- Beschleunigungswerte stammen aus einer Physik-Simulation; im Spiel leichte Abweichung möglich. Mit Trailer dauert es länger.
- ETS2-Updates können Defs ändern → neu bauen.
- Mods deaktivieren Achievements; vorher Savegame-Backup.
- Nicht mit SCS Software verbunden. Nutzung auf eigenes Risiko.

## Lizenz

MIT für Skripte, Doku und Grafiken — siehe [LICENSE](LICENSE) und
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

**English:** [README.md](README.md)
