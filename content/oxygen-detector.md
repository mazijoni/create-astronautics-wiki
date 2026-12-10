---
title: Oxygen Detector
summary: Observer-like block that outputs a full redstone signal while the block in front of it has breathable air; readable by Display Links.
section: Blocks and items
order: 6
image: tex/oxygen_detector.png
caption: Front, detecting
infobox: Oxygen Detector
infobox.ID: `createastronautics:oxygen_detector`
infobox.States: `facing`, `detecting`
infobox.Signal: 15 on every side except the front
infobox.Check_interval: 10 ticks (scheduled tick, no block entity)
infobox.Display_Link: Oxygen Status
infobox.Light: Level 6
infobox.Ponder: Yes
categories: Blocks, Life support, Redstone
---

The **Oxygen Detector** watches the block **in front of its face** for breathable air — the same test players breathe by (`PlayerEnvironmentHandler.hasOxygen`). While there is air, it switches to its lit "detecting" textures and puts out a constant **full-strength** redstone signal on every side except the front, the way Create's smart observer does.

- In a dimension with air (e.g. the Overworld), it always detects.
- In an airless dimension, it detects only inside a sealed room an [[oxygen-fan|Oxygen Fan]] is supplying.

Like an observer, it never conducts the signal it outputs. Its indicator glows dimly either way — red with no oxygen, light blue with it — under a coloured-lighting mod (`assets/createastronautics/light/emitters.json`).

A Create **Display Link** reading it shows whether there is oxygen (display source `createastronautics:oxygen_status`, label "Oxygen").

## Placement

The face points back at whoever placed it, so on a wall it looks out into the room; sneaking flips it. A wrench rotates it and sneak-wrenching picks it up. Mined with a pickaxe or axe.

## Recipe

`E` / `C` / `O` — electron tube, titanium casing, observer (vertical).

## Uses

- Turn lights or alarms on when a room loses pressure.
- Interlock airlock doors so the inner door only opens while the airlock is pressurised.
- Combined with a Titanium Vent it makes the [[smart-titanium-vent|Smart Titanium Vent]].
