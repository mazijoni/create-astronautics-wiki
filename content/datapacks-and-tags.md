---
title: Datapacks and tags
summary: Every block tag, data file and JSON registry the mod reads, with default contents and how to extend or override them from a datapack or addon.
section: Developers
order: 4
categories: Developers, Datapacks
---

A lot of the mod's behaviour is data-driven. Everything on this page can be changed with a datapack, or from an addon's own `data/` folder, without Java.

## The mod's block tags

All in `data/createastronautics/tags/block/`. To add to a tag, ship a file at the same path with `"replace": false`.

| Tag | Default contents | Effect |
|---|---|---|
| `#createastronautics:solid_rocket_fuel` | `minecraft:coal_block`, `#c:storage_blocks/coal`, `#c:storage_blocks/charcoal` (optional) | What [[solid-rocket-booster|boosters]] burn |
| `#createastronautics:exhaust_passes_through` | Iron bars, chain, all copper grates, Create andesite/brass/copper bars and scaffolding, metal girder (optional) | Exhaust goes straight through: no efficiency loss, no melting |
| `#createastronautics:exhaust_proof` | Obsidian, crying obsidian, netherite block, ancient debris, reinforced deepslate | Blocks the nozzle but never turns to magma |
| `#createastronautics:air_passes_through` | `titanium_vent` | Never seals a face, even if its shape is full |
| `#createastronautics:blocks_air` | `create:fluid_tank` | Always seals the face air is leaving through |
| `#createastronautics:lunar_ore_replaceables` | Lunar stone, moon slate, lunar andesite, lunar gravel | Moon ore placement |
| `#createastronautics:lunar_stone_ore_replaceables` | Lunar stone, lunar andesite, lunar gravel | Moon ores (stone variant) |
| `#createastronautics:moon_slate_ore_replaceables` | Moon slate | Moon ores (slate variant) |
| `#createastronautics:moon_carver_replaceables` | Overworld carver replaceables + Moon blocks | What Moon caves and rilles can cut |
| `#createastronautics:planet_carver_replaceables` | Moon carver + Nether carver replaceables, smooth basalt, magma | What planet caves can cut |

### Example: a launch pad of your own grate

`data/createastronautics/tags/block/exhaust_passes_through.json`

```json
{ "replace": false, "values": ["youraddon:steel_grate"] }
```

### Example: a glass block that doesn't seal

`data/createastronautics/tags/block/air_passes_through.json`

```json
{ "replace": false, "values": ["youraddon:mesh_glass"] }
```

## Tags the mod adds to other namespaces

| Tag | Added |
|---|---|
| `#minecraft:mineable/pickaxe`, `#minecraft:mineable/axe` | Its blocks (fan and detector are in both) |
| `#minecraft:needs_stone_tool` / `needs_iron_tool` / `needs_diamond_tool` | Moon iron ores / booster and titanium casing / crystallite ores |
| `#minecraft:doors`, `#minecraft:trapdoors` (block and item) | Titanium door and trapdoor |
| `#minecraft:stone_tool_materials`, `#minecraft:stone_crafting_materials` | Lunar cobblestone, moon cobbled slate |
| `#minecraft:bypasses_armor`, `bypasses_wolf_armor`, `is_drowning`, `no_impact`, `no_knockback`, `wither_immune_to` (damage type) | `createastronautics:vacuum` |
| `#create:casing` | Titanium casing |
| `#sable:heavy` / `normal` / `light` / `super_light` / `quarter_volume` / `diode` | Mass and volume classes for Sable physics |

Sable mass classes: lunar rock and the booster are **heavy**; ores, moon dust, gravel, moonstone block, oxygen fan, detector and encased pipe are **normal**; titanium casing, encased shaft/cogwheels, vents, doors and pointed moonstone are **light**; burnt torches are **super light** and **quarter volume**; the redstone regulator is a **diode**.

## Sable dimension physics

`data/createastronautics/dimension_physics/<dimension>.json` sets Sable's physics per dimension. Override a file to change how ships behave there.

```json
{
  "dimension": "astronautics:moon",
  "base_gravity": [0.0, -1.8333333, 0.0],
  "base_pressure": 0.0,
  "universal_drag": 0.0,
  "magnetic_north": [0.0, 0.0, 0.0]
}
```

| Dimension | Gravity (b/s²) | Pressure |
|---|---|---|
| `deep_space` | 0 | 0 |
| `moon` | 1.833 | 0 |
| `mercury` | 4.158 | 0 |
| `venus` | 9.944 | 2.0 |
| `mars` | 4.169 | 0.01 |

These only affect Sable ships. Player, mob and item gravity is set in code (`ModDimensions.gravityScale`).

## Dimensions and world generation

| Path | Contents |
|---|---|
| `data/astronautics/dimension/*.json` | The five dimensions. Deep Space is a flat generator of one air layer in `minecraft:the_void`; the others are noise generators with a fixed biome |
| `data/createastronautics/dimension_type/*_type.json` | Height (−64 to 1,007 on worlds; −2,032 to 2,031 in Deep Space), effects ID, beds, ultrawarm |
| `data/createastronautics/worldgen/biome/*.json` | `moon`, `mercury`, `venus`, `mars` — features, no precipitation |
| `…/worldgen/noise_settings/*.json` | Terrain per world; the Moon uses lunar stone as default block |
| `…/worldgen/noise/*.json`, `…/density_function/*.json` | Terrain, cave and surface noises |
| `…/worldgen/configured_carver/*.json` | `lunar_rille`, `planet_cave`, `planet_canyon`, `hot_planet_*` |
| `…/worldgen/configured_feature/`, `placed_feature/` | Moon ores, `moonstone_cluster`, `crater_material` |

Custom worldgen types usable in your own JSON: density function `createastronautics:crater_field`, features `createastronautics:crater_material` and `createastronautics:moonstone_cluster`.

Overriding the dimension or biome files works, but the mod's code still assumes the five dimensions exist under these IDs (gravity, airlessness, sky, travel). Adding *new* planets needs code; see [[extension-points]].

## Recipes, loot tables, advancements

Standard locations under `data/createastronautics/`: `recipe/` (including `crushing/`, `mixing/`, `splashing/`, `item_application/`, `stonecutting/`), `loot_table/blocks/`, `advancement/astronautics/`, `damage_type/vacuum.json`. See [[recipes]] and [[advancements]].

## Client resources

| Path | Contents |
|---|---|
| `assets/createastronautics/lang/en_us.json` | All text, including goggle readouts and tooltips |
| `assets/createastronautics/light/emitters.json` | Coloured-light emitters for colored-lighting mods |
| `assets/createastronautics/simulated/sections/astronautics.json` | The Astronautics section in the Create Simulated tab |
| `assets/createastronautics/ponder/*.nbt` | Ponder scenes: oxygen fan, oxygen detector, solid rocket booster, redstone regulator |
| `assets/createastronautics/textures/environment/*.png` | Planet cube-net textures (64×64) |
| `assets/createastronautics/textures/gui/sprites/planet_banner/<name>.png` | Creative tab banners (162×18 per frame; add frames to animate) |
