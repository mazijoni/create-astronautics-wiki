---
title: Getting to space
summary: How ships and players move between the Overworld, Deep Space and the planets - heights, arrival rules, what gets carried along.
section: Basics
order: 3
categories: Gameplay, Space travel
---

*This article is about crossing between dimensions. For the layout of space itself, see [[solar-system]] and [[deep-space]].*{.hatnote}

There are no portals or launch menus in Create Astronautics. You fly. A Sable ship (or a player flying on their own, e.g. with an elytra) that climbs high enough above a world is moved into [[deep-space|Deep Space]] just off that world, and anything in Deep Space that flies *into* a world is moved down onto its surface. The work is done server-side by `SpaceTransitionHandler`.

## Leaving a world

| From | Leave above | Arrive in Deep Space |
|---|---|---|
| Overworld | Y **20,000** (`spaceTransitionHeight`) | Straight out from the matching spot on the Earth's cube |
| Moon, Mercury, Venus, Mars | Y **1,000** | Straight out from the matching spot on that world's cube |

The arrival point is pushed `transitionSafeOffset` (default 1,000) blocks clear of the world's surface so the ship cannot fall straight back in. Both values are in the [[configuration]].

## Landing on a world

In Deep Space, every world is a giant cube (see [[solar-system]]). Flying into one moves you to its dimension. Where you come down depends on where you hit: the point on the cube is turned into a longitude and latitude, and those become the X and Z of the surface dimension. Because the worlds turn, the same patch of ground comes round under you once per local day.

| Arrive on | Ships arrive at | Players flying alone |
|---|---|---|
| Overworld (the Earth) | Y 19,000 (transition height minus safe offset) | About 200 blocks above the ground, with 60 s of Slow Falling |
| Moon, Mercury, Venus, Mars | Y 700 | About 200 blocks above the ground, with 60 s of Slow Falling |

## What gets carried

A ship is moved with `SubLevelWarper`, which takes:

- The ship itself and **every ship Sable considers connected** to it — ropes, springs, swivel bearings and docked ships come along.
- **Every entity standing on or riding** any of them. Players within 10 blocks of a ship's bounds count as aboard.
- Seated players keep their seat.

The ship is rebuilt block-by-block in the new dimension and arrives at rest. Block entities that store positions of other blocks (kinetic sources, bearings, belts, ropes…) have those positions rewritten by NBT fixers. **Contraptions mounted on the ship are disassembled** during the move. Addon developers whose blocks store positions or ship UUIDs should read [[ship-transfer]].

## Seamless transition

When a player crosses with a ship, the server sends a `SeamlessTransitionPayload` before the dimension change. While it is active the client suppresses vanilla's "Loading terrain…" screen, so the climb reads as one continuous flight. The suppression runs on a timer so it can never get stuck on.

## Gravity on the way

In Deep Space, every world except the Earth pulls on nearby ships and players with its real surface gravity, falling off with distance. A ship that is not moving sideways fast enough falls in; one that is goes into orbit. The [[deep-space#navigation-display|navigation display]] shows the speed needed. The Earth's pull is off by default (`earthGravity`) so stations parked just outside the Overworld stay put.

## Debug command

`/astronautics_move_ship <dimension>` (permission level 2) moves the ship the player is standing on or seated in to another dimension. It was written to test cross-dimension ship reconstruction and is not the intended way to travel.

## See also

- [[configuration]]
- [[ship-transfer]]
- [[deep-space]]
