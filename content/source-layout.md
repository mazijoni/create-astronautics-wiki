---
title: Source layout
summary: Map of the mod's Java packages and resource folders - which class does what, so you know where to look in the source.
section: Developers
order: 6
categories: Developers
---

The source is at [github.com/mazijoni/create-astronautics](https://github.com/mazijoni/create-astronautics), about 12,700 lines of Java under `src/main/java/com/createastronautics/`. Most classes open with a long comment explaining *why* they work the way they do, which is the best documentation after this wiki.

## Root package `com.createastronautics`

| Class | Role |
|---|---|
| `CreateAstronautics` | `@Mod` entry point: registers every `DeferredRegister`, capabilities, config, setup hooks |
| `ModDimensions` | Dimension keys, `isAirless`, `gravityScale` |
| `PlayerEnvironmentHandler` | Suffocation, suit oxygen drain, gravity/fall modifiers, vacuum sweep, lightning |
| `SupportSurface` | "Is there a floor or ship deck just below?" |
| `CreateAstronauticsSection` | Adds the Astronautics section to Simulated's creative tab |
| `PlanetBlocksTab` | The Astronautics Blocks creative tab with per-planet banners |

## Packages

| Package | Contents |
|---|---|
| `block` | Every block and block entity: booster, oxygen fan (+ `OxygenSealer`, `OxygenFanRegistry`, `OxygenAirCurrent`), detector, smart vent, docking packager, regulator, titanium encasing/door hooks, moon blocks, `ModBlocks`, `ModBlockEntities`, `ModBlockTags`, display sources |
| `item` | `ModItems`, space suit item/model, armour material |
| `fluid` | Oxygen fluid, fluid type, bucket, chestplate fluid handler, `ModDataComponents` |
| `space` | `CelestialBody`, `Spin`, `SkyTime`, `SpaceTransitionHandler`, `SubLevelWarper`, `SubLevelTemplate`, `ShipMoveFixers`, `PlanetSleepHandler`, debug command |
| `space.fixer` (+ `create`, `simulated`) | NBT fixers for ship transfer |
| `space.mixin` | Common mixins (gravity, time, void, logistics, creative tab) |
| `magnetic` | Magnetic boots: state attachment, toggle handling, pull effect |
| `network` | Payload types and registration |
| `worldgen` | Crater field density function, crater material and moonstone cluster features |
| `particle` | Particle type registration |
| `advancement` | `oxygenated_room` trigger |
| `config` | `Config` |
| `client` | HUD overlays (oxygen timer, vacuum frost, navigation), renderers, sounds, key mappings, seamless transition |
| `client.sky` | Solar system, star field, cloud layer, per-dimension sky effects, fog |
| `client.ponder` | Ponder scenes |
| `client.particle` | Rocket plume, oxygen mist |
| `client.compat.iris` (+ `mixin`) | Shader integration |

## Where to start reading

- **Life support:** `PlayerEnvironmentHandler` → `block.OxygenFanRegistry` → `block.OxygenFanBlockEntity` → `block.OxygenSealer`.
- **Travel:** `space.SpaceTransitionHandler` → `space.CelestialBody` → `space.SubLevelWarper` → `space.SubLevelTemplate`.
- **Propulsion:** `block.SolidRocketBoosterBlockEntity`.
- **Sky:** `client.sky.SolarSystemRenderer`, `client.sky.SkyLights`.

## Build files

`build.gradle` (ModDevGradle 2.0.143, Parchment 2024.11.17), `gradle.properties` (versions and mod metadata), `src/main/templates/META-INF/neoforge.mods.toml` (dependencies, mixin configs).
