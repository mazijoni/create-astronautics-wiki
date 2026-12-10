---
title: Recipes
summary: Every recipe the mod adds - crafting grids, Create processing, smelting, stonecutting - and the progression they form.
section: Gameplay
order: 4
categories: Gameplay, Recipes
---

All recipes live in `data/createastronautics/recipe/`. Ingredients written as `#c:…` are common tags, so any mod's matching item works.

## Progression

1. **Carbon dust** — crush coal in Create's crushing wheels (40% chance per coal).
2. **[[titanium|Titanium ingot]]** — superheated mixing: 2 iron ingots + 1 quartz + 1 carbon dust.
3. **Titanium casing** — apply a titanium ingot to a stripped log or stripped wood.
4. Build the [[brass-space-suit]], [[oxygen-fan|oxygen fans]], [[smart-titanium-vent|vents]] and [[solid-rocket-booster|boosters]].

## Crafting

Grids are written row by row; a space is an empty slot.

| Result | Grid | Key |
|---|---|---|
| [[solid-rocket-booster|Solid Rocket Booster]] | `BSB` / `ARA` / `ICI` | B brass ingot, S brass sheet, A andesite alloy, R redstone, I iron sheet, C chute |
| [[oxygen-fan|Oxygen Fan]] | ` P ` / `CI ` / ` S ` | P propeller, C fluid pipe, I industrial iron block, S shaft |
| [[oxygen-detector|Oxygen Detector]] | `E` / `C` / `O` | E electron tube, C titanium casing, O observer |
| Titanium Vent ×4 | `TTT` / `III` / `TTT` | T `#c:ingots/titanium`, I `#c:plates/iron` |
| [[smart-titanium-vent|Smart Titanium Vent]] | shapeless | titanium vent + oxygen detector |
| Titanium Door | `TT` / `GG` / `TT` | T titanium ingot, G `#c:glass_blocks/colorless` |
| Titanium Trapdoor ×2 | `TGT` / `TTT` | T titanium ingot, G colourless glass |
| [[docking-packager|Docking Packager]] | shapeless | packager + stock link |
| [[redstone-regulator|Redstone Regulator]] | `RCT` / `SQS` | R redstone dust, C brass plate, T redstone torch, S `#c:stones`, Q quartz |
| Brass Space Suit Helmet | `AAA` / `A A` / `BCB` | A amethyst shard, B brass ingot, C brass casing |
| Brass Space Suit | `B B` / `DCD` / `DAD` | B brass ingot, C copper backtank, D brass casing, A amethyst shard |
| Brass Space Suit Leggings | `DDD` / `B B` / `B B` | D brass casing, B brass ingot |
| Brass Space Suit Boots | `B B` / `A A` | B brass ingot, A amethyst shard |

## Create processing

| Type | Input | Output |
|---|---|---|
| Crushing (150 ticks) | Coal | Carbon Dust (40%) |
| Mixing, **superheated** | 2 × `#c:ingots/iron`, quartz, carbon dust | Titanium Ingot |
| Item application | `#c:stripped_logs` + titanium ingot | Titanium Casing |
| Item application | `#c:stripped_woods` + titanium ingot | Titanium Casing |
| Splashing (bulk washing) | Lunar Andesite | Andesite |

Titanium Casing can also be applied to Create shafts, cogwheels, large cogwheels and fluid pipes to make titanium-encased versions; see [[titanium]].

## Smelting and stonecutting

| Input | Output |
|---|---|
| Lunar Cobblestone (smelt) | Lunar Stone |
| Moon Cobbled Slate (smelt) | Moon Slate |
| Lunar Stone (stonecutter) | stone bricks, chiseled stone bricks, stone slab/stairs, stone brick slab/stairs/wall |
| Lunar Cobblestone (stonecutter) | cobblestone slab/stairs/wall |
| Moon Cobbled Slate (stonecutter) | polished deepslate and its slab/stairs/wall, deepslate bricks/tiles and their slabs/stairs/walls, chiseled deepslate, cobbled deepslate slab/stairs/wall |

## Moon stone as a vanilla substitute

Lunar Cobblestone and Moon Cobbled Slate are in `#minecraft:stone_tool_materials` and `#minecraft:stone_crafting_materials`, so they make stone tools and furnaces. There are also direct recipes that turn moon rock into the vanilla block or item normally made from stone or cobblestone:

- **From Lunar Cobblestone:** cobblestone stairs, slab and wall; piston; dispenser; dropper; observer; lever; mossy cobblestone (with moss block or vine); andesite; diorite.
- **From Lunar Stone:** stone bricks; smooth stone; stone stairs and slab; stone button; stone pressure plate; stonecutter; repeater; comparator.
- **From Moon Cobbled Slate:** cobbled deepslate stairs, slab and wall; polished deepslate.

## Oxygen

No recipe in the mod produces oxygen. The `createastronautics:oxygen` fluid and the Oxygen Bucket exist and are consumed by fans and suits, but survival players need another source — a datapack recipe or an addon. See [[extension-points]].
