---
title: The Moon
summary: The astronautics:moon dimension - 1/6 gravity, terrain with craters and rilles, moonstone grottoes, lunar ores and building blocks.
section: Worlds
order: 3
image: tex/moon.png
caption: The Moon's texture as seen from space
infobox: The Moon
infobox.Dimension_ID: `astronautics:moon`
infobox.Biome: `createastronautics:moon`
infobox.Gravity: 1/6 of the Overworld's
infobox.Air: None
infobox.Day_length: 72,000 ticks (3 Minecraft days)
infobox.Build_range: Y −64 to 1,007
infobox.Leave_above: Y 1,000
infobox.Beds: Work (set spawn, skip the Moon's night)
categories: Worlds, Dimensions
---

**The Moon** is the first world reached from the Earth and, so far, the only one with blocks of its own. Its sky is black and, at night, lit by the Earth.

## Terrain

The Moon uses its own noise settings (`worldgen/noise_settings/moon.json`) with lunar stone and moon slate in place of stone and deepslate, under a layer of moon dust.

- **Impact craters** are built into the terrain height itself by a custom density function (`createastronautics:crater_field`, class `CraterFieldDensityFunction`), so they can be any size without chunk-border seams. Each grid cell may hold one crater with a random centre, radius and depth, and the rim is roughened by sine harmonics so craters look weathered rather than round.
- **Crater floors** have most of their moon dust stripped back to bare stone, gravel and andesite by the `crater_material` feature, as if blasted by the impact.
- **Rilles and caves** are cut by the `lunar_rille` and `planet_cave` carvers.
- **Moonstone grottoes** appear in only some regions: a crust of Moonstone Block grows over cave walls, and Pointed Moonstone spikes grow from that crust.

## Blocks

| Block | Behaviour |
|---|---|
| Moon Dust | Falls like sand; the surface layer |
| Lunar Stone | Like stone; drops Lunar Cobblestone unless mined with Silk Touch |
| Lunar Cobblestone | Like cobblestone; smelts to Lunar Stone |
| Moon Slate | Like deepslate (pillar block) |
| Moon Cobbled Slate | Like cobbled deepslate; smelts to Moon Slate |
| Lunar Gravel | Falls; sometimes drops flint |
| Lunar Andesite | Always drops itself; **wash it** (bulk splashing) to get real andesite |
| Moonstone Block | Like dripstone block |
| Pointed Moonstone | Like pointed dripstone — stacks, falls, drips into cauldrons |

Moon stone works as a substitute for vanilla stone in many recipes; see [[recipes#moon-stone-as-a-vanilla-substitute]].

## Ores

| Ore | Stone variant | Drop | Tool |
|---|---|---|---|
| Lunar Coal Ore | Moon Slate Coal Ore | Coal (0–2 XP) | Wooden pickaxe |
| Lunar Iron Ore | Moon Slate Iron Ore | Raw iron | Stone pickaxe |
| Crystallite Ore | Moon Slate Crystallite Ore | Exactly one Crystallite, no Fortune bonus (3–7 XP); glows at light level 10 | Diamond pickaxe |

**Crystallite** has no use yet — it's a raw material waiting for a processing chain. The biome places coal (upper and lower), iron and crystallite (deep, middle, small) ore features. Feature files for other ores exist in the data folder but are unused placeholders.

## Conditions

All [[life-support]] rules apply: no air, fire goes out, water above Y 40 freezes, grass turns to dirt. Gravity is 1/6, and players take no fall damage. Sound is muffled. Sable ships feel 1.83 blocks/s² of gravity and no air pressure, so balloons and propellers have nothing to push against.
