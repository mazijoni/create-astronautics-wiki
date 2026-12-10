---
title: Oxygen Fan
summary: Create encased fan with an oxygen tank that keeps a sealed room breathable - capacity, oxygen use, nozzle and pipe setup, goggle readout.
section: Blocks and items
order: 1
image: tex/oxygen_fan.png
caption: Side of the Oxygen Fan
infobox: Oxygen Fan
infobox.ID: `createastronautics:oxygen_fan`
infobox.Type: Kinetic block (Create encased fan)
infobox.Block_entity: `createastronautics:oxygen_fan` (`OxygenFanBlockEntity`)
infobox.Tank: 1,000 mB of oxygen, fill-only
infobox.Room_capacity: 1.5 blocks per RPM, 27 – 3,375
infobox.Needs: Rotation, a Create Nozzle, oxygen
infobox.Mining: Pickaxe; strength 1.25
infobox.Ponder: Yes
categories: Blocks, Life support, Kinetic blocks
---

The **Oxygen Fan** is a reskinned Create Encased Fan with a small oxygen tank. On the Moon, in Deep Space or on a planet, a running fan with a Create **Nozzle** on its outlet keeps the closed room the nozzle sits in breathable — as long as it has oxygen.

## Setting one up

1. Place the fan and give it rotation like any Create fan.
2. Put a **Create Nozzle** on its outlet. The air comes out of every open side of the nozzle, so a nozzle in a corner still supplies the room it touches.
3. Pipe **oxygen** into the pipe port on one side. The tank only accepts oxygen and never gives it back. Wrench the fan's front or back face to move the pipe port to another side; wrench a side face to turn the whole fan.
4. Make sure the room is sealed — see [[oxygen-sealing]].

The fan's air current is hidden from the nozzle, so it **does not push** entities or items around the room.

## Capacity

A fan can keep `|RPM| × 1.5` blocks of room breathable, clamped between **27** and **3,375** (a 15×15×15 room). Other running fans with oxygen whose nozzles are inside the same space add their capacity; see [[oxygen-sealing#several-fans]].

## Oxygen use

Costs are tracked as fractions and taken from the tank in whole millibuckets:

- **Upkeep:** 0.0015 mB per sealed block per tick.
- **Breathing:** 0.05 mB per tick for every creature breathing in the room.

The cost is split among all fans serving the room in proportion to their capacity. A 100-block room with one person in it uses a full tank in about 80 seconds. The room only counts as supplied while the tank keeps up.

## Goggle readout

Looking at the fan with Engineer's Goggles shows its status and numbers:

| Status | Meaning |
|---|---|
| Supplying Air | Working |
| Out of Oxygen! | Tank empty |
| Room is Not Sealed! | The flood reached the outside; follow the mist to the leak |
| Room is Too Big! | Closed, but larger than the fans can fill |
| Checking Room... | First flood still running |
| Needs a Nozzle | No nozzle on the outlet |
| Not Spinning | No rotation |
| Air Here is Already Breathable | In a dimension with air; the fan does nothing |

It also shows room filled / room size against the largest room it can fill (split into capacity from its own speed and from other fans), oxygen usage in mB/s, time until empty, and oxygen stored.

## Recipe

` P ` / `CI ` / ` S ` — P propeller, C fluid pipe, I industrial iron block, S shaft.

## Technical

- `OxygenFanBlockEntity extends EncasedFanBlockEntity`; `OxygenFanBlock extends EncasedFanBlock`.
- Block state adds `pipe_rotation` (horizontal direction) for the pipe port side.
- Fluid capability is registered on the block entity; only the port face accepts fluid.
- Every loaded fan registers itself in `OxygenFanRegistry` by dimension.
- `isSupplying(BlockPos)`, `drainOxygen(float)`, and the static `capacityAtNozzle(Level, BlockPos, @Nullable OxygenFanBlockEntity)` are public.
- `TANK_CAPACITY_MB = 1000`, `BREATHING_DRAIN_MB = 0.05f` are public constants.
- The room check runs on both sides from synced state; whether the room is *active* is decided by the server and synced.
