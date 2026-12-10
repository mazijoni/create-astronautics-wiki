---
title: Solid Rocket Booster
summary: Redstone-lit rocket engine that burns stacked coal blocks and pushes the Sable ship it is mounted on - fuel, thrust, efficiency, exhaust heat, clusters.
section: Blocks and items
order: 2
infobox: Solid Rocket Booster
infobox.ID: `createastronautics:solid_rocket_booster`
infobox.Block_entity: `createastronautics:solid_rocket_booster`
infobox.Fuel: Blocks in `#createastronautics:solid_rocket_fuel` (coal blocks)
infobox.Burn_time: 200 ticks per fuel block (config)
infobox.Thrust: 700 (config)
infobox.Activation: Redstone signal
infobox.Mining: Iron pickaxe or better
infobox.Sable_mass_class: heavy
infobox.Ponder: Yes
categories: Blocks, Propulsion
---

The **Solid Rocket Booster** is the mod's engine. While it has a redstone signal and fuel, it pushes whatever Sable ship it is built into, stays powered for redstone purposes, and blasts exhaust out of its nozzle.

## Placement

The booster can face any of the six directions. Like a dispenser, the **nozzle points back towards you** when placed; sneak to place it the other way. To build an upright rocket on the ground, sneak while placing it so the nozzle points down. Create's wrench rotates it afterwards.

The side opposite the nozzle is the **intake**, where fuel goes.

## Fuel

Fuel is not put *into* the booster — it is **built onto it**. Any block in `#createastronautics:solid_rocket_fuel` (blocks of coal, plus `#c:storage_blocks/coal` and `#c:storage_blocks/charcoal`) counts if it is within a **3 × 3 column reaching 4 blocks out** from the intake face.

- The booster burns one block at a time, each for `solidRocketBoosterFuelBlockBurnTicks` (default 200 ticks = 10 s), and removes it with the usual break particles but no drop.
- It eats the stack **from the far end inwards**, so an upright rocket burns down from the top.
- Neighbouring boosters reach into overlapping columns and simply share whatever is there.
- A full column (36 blocks) lasts 6 minutes for a single booster.

Losing the redstone signal **pauses** the burn countdown rather than wasting the block.

## Power and clusters

Boosters power each other: any booster touching a powered booster — directly or through a chain of touching boosters — is powered too. One redstone signal anywhere lights up the whole cluster (flood-filled up to 4,096 boosters).

## Thrust and efficiency

Thrust is `solidRocketBoosterThrust` (default 700) multiplied by **efficiency**. Efficiency is how far the exhaust gets before hitting something, out of **5 blocks**: a clear nozzle is 100 %, a fully blocked one 0 %. The exhaust is traced through the ship's own blocks first, then through the world beneath the ship.

Unlike propellers, a booster carries its own oxidiser: its thrust does **not** fall off as the ship speeds up or in thin air.

Blocks in `#createastronautics:exhaust_passes_through` (iron bars, chains, copper grates, Create bars, scaffolding and girders) let the exhaust straight through. That is what a launch pad should be made of.

## Exhaust heat

The first solid block in the plume is slowly cooked into **magma**: after 1 second if it is right against the nozzle, up to 5 seconds at the far end of the plume (20 ticks per block of distance). Blocks in `#createastronautics:exhaust_proof` (obsidian, crying obsidian, netherite block, ancient debris, reinforced deepslate) block the nozzle but never melt.

## Goggle readout

*Booster Stats:* status (Working / Not Powered / No Fuel!), efficiency, thrust output, number of fuel blocks stacked and total burn time remaining (an upper bound when boosters share a stack).

## Recipe

`BSB` / `ARA` / `ICI` — B brass ingot, S brass sheet, A andesite alloy, R redstone, I iron sheet, C chute.

## Technical

- Block: `SolidRocketBoosterBlock` (`IBE`, `IWrenchable`), states `facing` and `powered`.
- Block entity: `SolidRocketBoosterBlockEntity extends SmartBlockEntity` and implements Sable's propeller interface (`BlockEntityPropeller`): `getBlockDirection()` is the nozzle, `getScaledThrust()` ignores airflow.
- Public constant: `FUEL_STACK_HEIGHT = 4`.
- Particles: `createastronautics:rocket_plume`.
