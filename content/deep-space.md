---
title: Deep Space
summary: The astronautics:deep_space dimension - an empty, floorless, weightless void containing the solar system, plus the navigation display.
section: Worlds
order: 2
infobox: Deep Space
infobox.Dimension_ID: `astronautics:deep_space`
infobox.Dimension_type: `createastronautics:deep_space_type`
infobox.Generator: Flat, a single layer of air (`minecraft:the_void` biome)
infobox.Build_range: Y −2,032 to 2,031
infobox.Gravity: 0 (worlds pull nearby objects)
infobox.Air: None
infobox.Beds: Don't work (no explosion)
infobox.Reached_from: Overworld above Y 20,000, any planet above Y 1,000
categories: Worlds, Dimensions, Space travel
---

**Deep Space** is the dimension between worlds. It generates nothing — the [[solar-system|Sun and planets]] in it are drawn in the sky and handled as maths, not as blocks — so everything there is something you brought.

## Properties

- **No gravity.** Players float; [[magnetic-boots]] give normal gravity back near a deck. Sable's gravity in `dimension_physics/deep_space.json` is zero, with zero air pressure and drag.
- **Gravity wells.** Near any world but the Earth, its gravity pulls you in; fly into a world to land on it. See [[getting-to-space]].
- **No floor.** The worlds reach thousands of blocks below the lowest buildable block, so the void does not kill players, passengers or dropped items there (`DeepSpaceVoidMixin`).
- **No air, no sound.** Everything in [[life-support]] applies, and sound is silent.
- **Always lit.** The Sun is wherever it really is in the sky; shader packs see it as permanent day.
- **No sleeping or respawning.** Using a bed on a ship tells you so rather than exploding.

## Navigation display

In Deep Space, a panel at the top left lists every world you can fly to, the Earth included, nearest first:

- How far off its surface you are.
- Which way to turn to face it, relative to where you are looking (e.g. "35° left, 10° up", or "ahead" within 5°). It reads the same in a pilot's seat as on foot; aboard a ship, your position is taken in the ship's frame.
- Over the Earth it also points to where the Overworld's spawn currently is, since the Earth turns.
- In **low orbit** over a world (below `lowOrbitAltitude`, default half a radius), it shows your altitude and the sideways speed needed to stay up. Slower than that and the world's gravity brings you down.

It is hidden on the F3 debug screen and with the HUD off.

## The sky

The client draws the solar system from your exact position: each world in its true direction and apparent size, turned as it is at that moment and lit from the Sun's real direction, plus a real star field (`SolarSystemRenderer`, `RealisticStarField`, `DeepSpaceSpecialEffects`). The same renderer draws the sky on every surface and in the Overworld. See [[shader-compatibility]].
