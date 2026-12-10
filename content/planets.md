---
title: Planets
summary: Mercury, Venus and Mars - their dimension IDs, gravity, atmosphere, day length, terrain and ores.
section: Worlds
order: 4
categories: Worlds, Dimensions
---

Besides [[the-moon|the Moon]], the mod adds three planet surfaces. Each has its own noise-based terrain, biome, sky colour and gravity, but no blocks of its own yet — their sections in the **Astronautics Blocks** creative tab are empty placeholders.

| | Mercury | Venus | Mars |
|---|---|---|---|
| Dimension | `astronautics:mercury` | `astronautics:venus` | `astronautics:mars` |
| Biome | `createastronautics:mercury` | `createastronautics:venus` | `createastronautics:mars` |
| Gravity (players, mobs, items) | 0.378 | 0.904 | 0.379 |
| Sable ship gravity (b/s²) | 4.158 | 9.944 | 4.169 |
| Sable air pressure | 0 | 2.0 (thick) | 0.01 (thin) |
| Breathable | No | No (CO₂) | No (CO₂) |
| Player fall damage | None | Normal | None |
| Day length | 96,000 ticks (4 days) | 144,000 ticks (6 days, backwards) | 24,660 ticks |
| Ultrawarm (water evaporates) | Yes | Yes | No |
| Vanilla ore features | Iron, gold, diamond | Gold, diamond, copper | Iron, redstone, copper |
| Sky | Black | — | Butterscotch |

Each planet has its own terrain, cave and surface noises (`worldgen/noise/<planet>_*.json`), density functions and noise settings. Caves and canyons are cut by the `planet_cave`, `planet_canyon` and (on the hot worlds) `hot_planet_*` carvers.

Air pressure matters only to Sable — ships on Venus get far more lift and drag than on Mars — while for breathing, fire and plants all three count as airless.

Mercury's and Venus's dimension types are ultrawarm, like the Nether. Venus's 177° tilt means it turns backwards.

To get there, fly to the planet in [[deep-space|Deep Space]] (see [[solar-system]] for positions) and fly into it.
