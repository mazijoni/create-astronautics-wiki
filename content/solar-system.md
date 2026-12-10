---
title: Solar system
summary: The to-scale model of the Sun, Earth, Moon, Mercury, Venus and Mars - positions, sizes, day lengths, axial tilts, gravity wells and how each world's surface map is laid out.
section: Worlds
order: 1
image: tex/earth.png
caption: The Earth's texture, a 64×64 cube net
infobox: Solar system
infobox.Defined_in: `space.CelestialBody`, `space.Spin`
infobox.Scale: 1 block = 1 km (sizes); distances compressed
infobox.Sun_position: (0, 0, −150,000)
infobox.Bodies: Earth, Moon, Mercury, Venus, Mars
infobox.Shape: Cubes, turning on tilted axes
categories: Worlds, Space travel, Developers
---

[[deep-space|Deep Space]] *is* the solar system. Every world in it is a giant textured cube that sits at a fixed point, turns on its real axial tilt, and has its own dimension for its surface. Each world is defined as a `CelestialBody` record; the list is `CelestialBody.ALL`.

## Bodies

Sizes are real radii at one block per kilometre (`halfSize` is half the cube's edge). Distances are squeezed so that the Sun is 150,000 blocks from the Earth; otherwise a trip would take days. All coordinates are Deep Space coordinates.

| Body | Dimension | Centre (X, Y, Z) | Half-size | Distance from Earth | Distance from Sun | Surface gravity |
|---|---|---|---|---|---|---|
| Sun | — | (0, 0, −150,000) | 8,000 | 150,000 | — | — |
| Earth | `minecraft:overworld` | (0, 0, 0) | 6,371 | — | 150,000 | 11 b/s² (off by default) |
| Moon | `astronautics:moon` | (28,010, 3,576, 10,131) | 1,737 | ≈ 30,000 | ≈ 162,600 | 11 × 1/6 |
| Mercury | `astronautics:mercury` | (33,296, 0, −102,448) | 2,440 | ≈ 107,700 | ≈ 58,000 | 11 × 0.378 |
| Venus | `astronautics:venus` | (−37,092, 0, −48,090) | 6,052 | ≈ 60,700 | ≈ 108,500 | 11 × 0.904 |
| Mars | `astronautics:mars` | (59,166, 0, 70,811) | 3,390 | ≈ 92,300 | ≈ 228,600 | 11 × 0.379 |

11 blocks/s² is Sable's Overworld gravity; every world's pull is its share of that. The Sun is only a light in the sky — you cannot go there.

## Spin and days

Tilts are real. Day lengths keep the real order but are squeezed so even the slowest world visibly turns (`Spin`):

| Body | Axial tilt | Day length (ticks) | In Minecraft days |
|---|---|---|---|
| Sun | 7.25° | 240,000 | 10 |
| Earth | 23.44° | 24,000 | 1 |
| Moon | 6.68° | 72,000 | 3 |
| Mercury | 0.03° | 96,000 | 4 |
| Venus | 177.36° (turns backwards) | 144,000 | 6 |
| Mars | 25.19° | 24,660 | ≈ 1.03 |

Every world runs off the Overworld's day clock, so `/time`, sleeping and `doDaylightCycle` work everywhere; each world just stretches that clock over its own day length. The Overworld's own day is the Earth's. `SkyTime` holds a moment as `(gameTime, dayTime, partialTick)` and is computed the same way on server and client, so what you see is where you land.

## Surface maps

A world's dimension is its whole surface unrolled like a map:

- **X** is longitude (how far round), **Z** is latitude (north is −Z, as in vanilla).
- One block of X or Z is worth `halfSize × surfaceScale` blocks per radian; `surfaceScale` is 4 for the Earth and 2 for every other world.
- The middle of the map (X 0, Z 0) faces the Sun at that world's noon.
- Latitude stops just short of the poles.

| World | Map units per radian | Once round (X) | Equator to pole (Z) |
|---|---|---|---|
| Earth (Overworld) | 25,484 | ≈ 160,000 | ≈ 40,000 |
| Moon | 3,474 | ≈ 21,800 | ≈ 5,460 |
| Mercury | 4,880 | ≈ 30,700 | ≈ 7,670 |
| Venus | 12,104 | ≈ 76,000 | ≈ 19,000 |
| Mars | 6,780 | ≈ 42,600 | ≈ 10,650 |

So the same spot on a world always lands you in the same place in its dimension, and leaving a dimension at some X/Z puts you in Deep Space straight out from the matching spot on the cube.

## Gravity wells

Every world except the Earth pulls on ships and players in Deep Space (`CelestialBody.gravityAt`):

- Strength is its surface gravity, falling off with the square of distance from its centre.
- Nothing past `gravityWellRadii` radii from the centre (default 4).
- The pull is added straight to a ship's velocity, so every part falls together regardless of mass.
- `orbitSpeed(pos)` gives the sideways speed needed to circle instead of falling in.
- The Earth only pulls if `earthGravity` is on in the [[configuration]].

## Useful methods

| Method | Returns |
|---|---|
| `CelestialBody.byDimension(key)` | The body whose surface is that dimension, or null |
| `contains(pos, time)` | Whether a Deep Space point is inside the cube |
| `altitude(pos, time)` | Distance to the nearest face (≤ 0 inside) |
| `inLowOrbit(pos, time)` | Within `lowOrbitAltitude × halfSize` of the surface |
| `arrivalFor(pos, time)` / `departureFor(surfacePos, clearance, time)` | Map between Deep Space and surface coordinates |
| `localDayTime(dayTime)` | That world's time of day on the 0–24,000 scale |
| `CelestialBody.totalGravityAt(pos)` | Combined pull of all worlds |

`CelestialBody.ALL` is an immutable list built in code; adding a world requires changing the mod. See [[extension-points]].
