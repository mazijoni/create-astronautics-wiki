---
title: Redstone Regulator
summary: Repeater-shaped diode that outputs one fixed signal strength (0-15, set with a slider) whenever its back is powered.
section: Blocks and items
order: 8
image: tex/redstone_regulator.png
caption: Redstone Regulator item
infobox: Redstone Regulator
infobox.ID: `createastronautics:redstone_regulator`
infobox.Block_entity: `createastronautics:redstone_regulator`
infobox.States: `facing`, `powered`, `signal` (0–15)
infobox.Delay: 1 tick
infobox.Sable_tag: `#sable:diode`
infobox.Ponder: Yes
categories: Blocks, Redstone
---

The **Redstone Regulator** turns any signal reaching its back into **one fixed strength** out of its front. The strength, 0 to 15, is set by holding right-click on the value box on top of the block to get a slider — the same way you set the delay on Create's Pulse Repeater, which it looks identical to.

Everything else about it is vanilla's diode: placement, the one-tick delay, powering the block in front, and popping off when its support is removed. The chosen strength is stored in the block state as `signal`, so changing it updates redstone in front immediately.

Use it to feed exact levels into comparators, analog lamps, or Create's analog-input machines from any on/off signal.

## Recipe

`RCT` / `SQS` — redstone dust, brass plate, redstone torch / any stone, quartz, any stone.

The models and textures are unmodified copies of Create's (MIT-licensed) pulse repeater assets.
