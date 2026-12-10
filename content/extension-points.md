---
title: Extension points and limits
summary: What an addon can hook into today, what is hard-coded, and ideas for addons that fill the gaps (oxygen production, new planets, other suits).
section: Developers
order: 7
categories: Developers
---

This page is a frank list of what is and isn't extensible in 0.4.17, so addon authors (and AI assistants helping them) don't go looking for hooks that don't exist.

## Open for extension

| What | How |
|---|---|
| Rocket fuel blocks | `#createastronautics:solid_rocket_fuel` |
| Launch pad / exhaust-transparent blocks | `#createastronautics:exhaust_passes_through` |
| Heat-proof blocks | `#createastronautics:exhaust_proof` |
| Blocks air passes through / that always seal | `#createastronautics:air_passes_through`, `#createastronautics:blocks_air` |
| Oxygen supply | Produce or insert `createastronautics:oxygen` into fans (fluid capability) and chestplates (item fluid capability) |
| Ship transfer of your block entities | `BlockEntityRegistry.publish*Fixer` — see [[ship-transfer]] |
| Sable gravity / pressure per dimension | `dimension_physics/*.json` |
| Reading environment state | `PlayerEnvironmentHandler.hasOxygen`, `OxygenFanRegistry`, `ModDimensions`, `CelestialBody` |
| Your own room checks | Instantiate `OxygenSealer`; override `isBlocked` / `extensionCapacity` |
| Advancements on sealed rooms | `createastronautics:oxygenated_room` trigger |
| Display Links | The mod's `oxygen_status` and `vent_status` sources |
| Shader packs | Uniforms and dimension IDs in [[shader-compatibility]] |

## Hard-coded today

| What | Where | Effect on addons |
|---|---|---|
| The list of worlds | `CelestialBody.ALL` (immutable `List.of`) | New planets can't join the solar system, travel or sky without changing the mod |
| Which dimensions are airless | `ModDimensions.isAirless` compares against the five keys | Another mod's dimension won't be treated as a vacuum |
| Gravity per dimension (entities) | `ModDimensions.gravityScale` | Same |
| What counts as a space suit | `PlayerEnvironmentHandler.isWearingFullSpaceSuit` checks the exact four items | Other mods' suits don't protect |
| Suit oxygen drain rate | Private constants in `PlayerEnvironmentHandler` | |
| Fan capacity and drain | Private constants in `OxygenFanBlockEntity` | |
| Vacuum sweep effects | `PlayerEnvironmentHandler.extinguishIfNeeded` | Can't add your own "freezes in vacuum" blocks by tag |
| Magnetic boots item | `MagneticBootsNetworkHandler.canActivate` | Only the Brass Space Suit Boots |
| Events | The mod posts no events | Use the static queries or mixins |

The only way to change hard-coded behaviour from an addon today is a mixin into the mod's classes, which will break whenever those classes change. If you need one of these opened up, open an issue on the [mod's repository](https://github.com/mazijoni/create-astronautics/issues) — a tag or registry would usually be the cleanest fix (e.g. a `#createastronautics:space_suits` item tag, or a datapack registry of celestial bodies).

## Gaps addons could fill

- **Oxygen production.** Nothing in the mod produces `createastronautics:oxygen`. An electrolyser, an algae farm, or a Create mixing/compacting recipe would make survival play possible without commands. A datapack recipe is the quickest route: a Create recipe with `createastronautics:oxygen` as a fluid result (copy the shape of one of Create's own fluid-result recipe files for your Create version).
- **Uses for crystallite.** It drops from the Moon's rarest ore and has no recipes.
- **Planet blocks.** Mercury, Venus and Mars have no blocks of their own; their creative-tab sections are empty.
- **Liquid-fuel engines**, landing legs, parachutes, life-support gauges, suit upgrades.
- **Content for Deep Space** — stations, asteroids — built on the existing transfer system.

## Stability

Nothing is marked as a stable API. Build against a specific version, and re-check [[api-reference]] when the mod updates.
