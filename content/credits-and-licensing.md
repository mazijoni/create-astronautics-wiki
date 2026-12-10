---
title: Credits and licensing
summary: The mod's licence, and the open-source projects parts of it were ported or adapted from.
section: About
order: 1
categories: About
---

## The mod

Create Astronautics is developed by **Maze Development** ([mazijoni](https://github.com/mazijoni)). The repository's `LICENSE` file is the **MIT License** (copyright 2026 Maze_joni), and `gradle.properties` sets `mod_license=MIT`.

## Ported and adapted code

The source credits these projects in its class comments:

| From | What | Licence noted in source |
|---|---|---|
| [Create-Cosmonautics](https://github.com/CosmonauticsTeam/Create-Cosmonautics) — "Dimensional Sable" module | Cross-dimension ship transfer (`SubLevelWarper`, `SubLevelTemplate`, `BlockEntityRegistry` and fixers, `ShipMoveFixers`), the shape of `SpaceTransitionHandler`, magnetic boots' pull, the far-away planet rendering trick | GPLv3 |
| KyanBirb ("sable touys") | Credited inside Cosmonautics' `SubLevelTemplate` | — |
| [Northstar-Redux](https://github.com/Astronauts-of-Create/Northstar-Redux) | Oxygen sealer flood-fill, sealing provider approach, block tags for air, space suit item | MIT |
| [Create](https://github.com/Creators-of-Create/Create) | Pulse repeater models and textures reused for the Redstone Regulator; Create's block entity lists for fixers | MIT |
| Vanilla Minecraft | `PointedMoonstoneBlock` is a near-verbatim port of `PointedDripstoneBlock` | — |

Create Aeronautics, Simulated, Sable and GeckoLib are runtime dependencies, not bundled.

## This wiki

This wiki was written from the mod's source code. Its content and build script live at [github.com/mazijoni/create-astronautics-wiki](https://github.com/mazijoni/create-astronautics-wiki). The visual style imitates Wikipedia's Vector skin; it is not affiliated with Wikipedia or the Wikimedia Foundation.
