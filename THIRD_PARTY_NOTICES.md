# Third-Party Notices

## Euro Truck Simulator 2

- Euro Truck Simulator 2 and all related names, logos and game assets are
  trademarks or copyrights of **SCS Software s.r.o.**
- This is an unofficial fan mod. It is not affiliated with or endorsed by SCS Software.
- The built `.scs` files contain modified configuration definitions derived from
  the game's `def.scs` (engine, transmission, damage, economy, bank and police data).
  They are intended for personal use with a legitimate copy of the game.
- The repository does **not** include extracted game files or game assets. You must
  extract `def.scs` from your own installation to rebuild the mod.

## sk-zk/Extractor

- Project: https://github.com/sk-zk/Extractor
- License: GPL-2.0
- Used as a separate tool to extract `def.scs` from a local ETS2 installation.
  It is **not** bundled or redistributed in this repository. The builder scripts
  only read the extracted `.sii` files.

## Fonts (asset generation only)

- The generated image assets (`assets/banner.png`, `assets/features.png`,
  `assets/icon.png`, `assets/icon.ico`) use the Windows system font **Bahnschrift**.
  No font files are distributed with this repository.
- Image assets were generated with Pillow (HPND). Pillow is not required at runtime.

## Python

- Builder scripts use only the Python standard library (PSF-2.0).
