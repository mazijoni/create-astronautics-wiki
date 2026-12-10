---
title: Oxygen sealing
summary: How the mod decides a room is sealed - the flood-fill algorithm, which block faces stop air, leaks, rooms that are too big, and how fans and vents combine.
section: Gameplay
order: 2
categories: Gameplay, Life support, Developers
---

A room is **sealed** when air pumped into it from an [[oxygen-fan|Oxygen Fan]]'s nozzle cannot reach the outside. The check is done by `com.createastronautics.block.OxygenSealer`, a port of Northstar-Redux's progressive block sealer with a few additions.

## The flood fill

1. The flood starts at the nozzle on the fan's outlet, going out through every open side of the nozzle.
2. It spreads from block to block through **open faces** (see below), checking at most **1,024 blocks per tick**, so large rooms take a few ticks.
3. It is re-run from scratch every **10 ticks**. The previous result stays in force until the new one finishes, so rooms don't flicker.
4. The fan's capacity is how many blocks it can keep breathable. If the flood runs out of space before reaching capacity, the room is **sealed**.
5. If it finds more space than that, it keeps going up to **4,096 blocks** (or the capacity, if larger) to tell two cases apart:
   - It runs out of space first: the room is closed but **too big** for the fans.
   - It is still going: the space is open to the vacuum — a **leak**.

## Which faces stop air

Air can move from one block to its neighbour unless either block closes the shared face. A face is closed when:

| Rule | Example |
|---|---|
| The block's real shape covers the **whole** face | Full blocks, slabs on their flat side, closed doors and trapdoors on the side they cover |
| The block is an Oxygen Fan | Any face |
| The block is a Smart Titanium Vent | All faces when closed, none when open |
| The block is in `#createastronautics:blocks_air` (checked on the side air is leaving from) | Create fluid tanks |

A face is **never** closed if the block is in `#createastronautics:air_passes_through` (the [[smart-titanium-vent|Titanium Vent]]), even if its shape is full. Both tags can be extended by datapacks; see [[datapacks-and-tags]].

Because the check uses the block's shape, stairs, fences, panes, open trapdoors and the like leak unless their solid side covers the face completely.

## Leaks

When a room leaks, the fan remembers the path the flood took to get out and shows it as a stream of faint oxygen-mist particles drifting toward the hole. If a room that **was** sealed breaks open, the fan finds the exact block face where the wall gave way and plays a gust of escaping air there (using Create Aeronautics' own gust effect and steam-vent sound). When several fans share the room, only one announces the break.

## Several fans

If the flood reaches the nozzle of **another** running oxygen fan that still has oxygen, that fan's capacity is added to the room's. All the fans then share the oxygen cost in proportion to their own capacity. A room can therefore be scaled up by adding fans rather than spinning one faster.

## Joining rooms

- A [[smart-titanium-vent|Titanium Vent]] lets air through on every side — rooms either side count as one.
- A [[smart-titanium-vent|Smart Titanium Vent]] runs its own flood through every face, as if it were open, and opens only if the fans it reaches can fill everything together. Otherwise it stays shut, so the room behind it keeps its air.

## Querying from code

```java
// Is this position inside any fan-supplied sealed room right now?
boolean ok = OxygenFanRegistry.isOxygenated(level, pos);

// Which fan is supplying it (null if none)?
OxygenFanBlockEntity fan = OxygenFanRegistry.findSupplier(level, pos);

// Would air cross from 'from' into its neighbour 'to'?
boolean blocked = OxygenSealer.isAirOccluded(level, from, to, direction);
```

The registry answers live, per position, by asking every loaded fan in that dimension. Nothing is cached per player. See [[api-reference]].
