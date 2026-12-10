---
title: Create Astronautics
summary: Overview of the mod - what it adds, what it needs, and how its parts fit together.
section: Basics
order: 1
image: icon.png
caption: The mod's icon
infobox: Create Astronautics
infobox.Developer: Maze Development (mazijoni)
infobox.Mod_ID: `createastronautics`
infobox.Dimension_namespace: `astronautics`
infobox.Version: 0.4.17 (at time of writing)
infobox.Minecraft: 1.21.1
infobox.Loader: NeoForge 21.1.244+
infobox.Java: 21
infobox.Requires: Create 6+, Create Aeronautics (with Simulated), Sable, GeckoLib 4+
infobox.Optional: Iris (shader support)
infobox.Main_package: `com.createastronautics`
infobox.License: MIT (see [[credits-and-licensing]])
infobox.Source: [github.com/mazijoni/create-astronautics](https://github.com/mazijoni/create-astronautics)
categories: Overview, Basics
---

**Create Astronautics** is a space exploration mod for *Minecraft: Java Edition* 1.21.1 on the NeoForge loader. It is an addon for [Create](https://modrinth.com/mod/create), built on top of Create Aeronautics and its physics library Sable. Where Create Aeronautics lets players fly ships made of Create machinery through the sky, Create Astronautics takes those ships past the atmosphere: into [[deep-space|Deep Space]], into orbit, and down onto [[the-moon|the Moon]] and the [[planets|inner planets]].

The mod adds rocket propulsion, a pressurised [[brass-space-suit|space suit]], room-scale [[life-support|life support]], five new dimensions, a to-scale [[solar-system|solar system]] model, and a custom sky that shader packs can light from.

## Overview

The mod is organised around four systems:

| System | What it does | Main article |
|---|---|---|
| Space travel | Moves Sable ships (with everything connected to them and everyone aboard) between the Overworld, Deep Space and each planet, with no loading screen. | [[getting-to-space]], [[solar-system]] |
| Propulsion | [[solid-rocket-booster|Solid Rocket Boosters]] burn stacked coal blocks and push the ship they're mounted on. | [[solid-rocket-booster]] |
| Life support | Vacuum suffocation, suit oxygen, sealed rooms kept breathable by oxygen fans, and the vacuum's effect on fire, water and plants. | [[life-support]], [[oxygen-sealing]] |
| Worlds | The Moon, Mercury, Venus and Mars as surface dimensions with their own gravity and day length; Deep Space joining them. | [[the-moon]], [[planets]], [[deep-space]] |

## Dimensions

| Dimension ID | Gravity | Breathable air | Notes |
|---|---|---|---|
| `minecraft:overworld` | 1 | Yes | Leaving above Y 20,000 takes you to Deep Space. |
| `astronautics:deep_space` | 0 | No | The solar system itself; no floor. |
| `astronautics:moon` | 1/6 | No | Only world with its own blocks so far. |
| `astronautics:mercury` | 0.378 | No | |
| `astronautics:venus` | 0.904 | No (carbon dioxide) | Thick atmosphere for Sable ships. |
| `astronautics:mars` | 0.379 | No (carbon dioxide) | Thin atmosphere for Sable ships. |

The dimension IDs use the shorter `astronautics` namespace so commands like `/execute in astronautics:moon run …` are easier to type. Every other registry entry (blocks, items, biomes, dimension types) uses the mod ID `createastronautics`. See [[registry-ids]].

## Dependencies

All of these are required at runtime (declared in `neoforge.mods.toml`):

- **NeoForge** 21.1.244 or newer, **Minecraft** 1.21.1.
- **Create** 6 or newer — machinery, casings, the encased fan the [[oxygen-fan|Oxygen Fan]] is built on, goggles, Ponder.
- **Create Aeronautics** — ships. It bundles **Simulated**, which owns the shared "Create Simulated" creative tab the mod adds an *Astronautics* section to.
- **Sable** — the physics engine. Ships are Sable *sub-levels*; the mod sets per-dimension gravity and air pressure for Sable and moves sub-levels between dimensions.
- **GeckoLib** 4 or newer — the animated space suit model.

**Iris** is optional. With it installed, shader packs are lit by the mod's own Sun and Moon; see [[shader-compatibility]].

The source was built against Create 6.0.10, Create Aeronautics 1.3.0, Simulated 1.3.0, Sable 2.0.3 and GeckoLib 4.7.2.

## Features at a glance

- **[[getting-to-space|Seamless space travel]]** — fly above Y 20,000 (configurable) and the ship crosses into Deep Space with everyone aboard.
- **[[solar-system|A to-scale solar system]]** — the Earth, Moon, Mercury, Venus and Mars are giant turning cubes at real size, lit by a real Sun. Each world pulls on nearby ships with its real surface gravity.
- **[[brass-space-suit|Brass Space Suit]]** — four armour pieces; the chestplate carries 30 minutes of oxygen.
- **[[oxygen-sealing|Sealed rooms]]** — [[oxygen-fan|Oxygen Fans]] flood-fill a room to check it is closed, then keep it breathable. [[smart-titanium-vent|Smart vents]] join rooms only when the fans can fill them.
- **[[life-support#the-vacuum-and-the-world|A hostile vacuum]]** — fire goes out, water freezes, grass dies, sound is muffled.
- **[[magnetic-boots|Magnetic boots]]** — stick to a ship's deck in zero gravity.
- **[[titanium|Titanium]]** — a new metal tier for casings, vents, sliding doors and encased shafts.
- **[[docking-packager|Docking Packager]]** — lets Create's stock tickers order from a docked ship's vault.
- **[[the-moon|Moon terrain]]** — impact craters, rilles, moonstone grottoes, lunar ores.

## History

Early versions called the Moon's rare ore *astrium*; it was renamed **crystallite** after 0.2.0, and registry aliases keep old worlds loading. An earlier *Dead Grass* block was removed — grass in a vacuum now turns to plain dirt, and any dead grass already placed is converted by alias. The space-transition code started as a port of Create-Cosmonautics' "Dimensional Sable" module and the room sealer as a port of Northstar-Redux's sealer; see [[credits-and-licensing]].

## See also

- [[installation]]
- [[blocks-and-items]]
- [[developer-guide]]
