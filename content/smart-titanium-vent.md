---
title: Smart Titanium Vent
summary: The Titanium Vent (a grate air always passes through) and the Smart Titanium Vent (opens only when the oxygen fans can fill every room it joins).
section: Blocks and items
order: 5
image: tex/smart_titanium_vent.png
caption: Smart Titanium Vent, open
infobox: Titanium Vents
infobox.Titanium_Vent: `createastronautics:titanium_vent`
infobox.Smart_Titanium_Vent: `createastronautics:smart_titanium_vent`
infobox.Smart_vent_block_entity: `createastronautics:smart_vent`
infobox.States: `facing`, `open`, `powered`
infobox.Redstone: 15 from every side but the face, while air is in front
infobox.Display_Link: Vent Status (open / closed)
categories: Blocks, Life support, Redstone
---

## Titanium Vent

A solid titanium grate that **air passes straight through on every side**, even though it is a full block you can walk on. Use it to join rooms that an [[oxygen-fan|Oxygen Fan]] should fill as one space. It is in `#createastronautics:air_passes_through`.

Recipe: `TTT` / `III` / `TTT` (titanium ingot, iron plate) → 4 vents.

## Smart Titanium Vent

A Titanium Vent with an [[oxygen-detector|Oxygen Detector]] built in (shapeless recipe: one of each). It decides for itself whether to let air through.

Placed between a room a fan is supplying and the rooms around it, it **opens only when the fans can fill all of them together** without running over capacity. If the joined space would be too big, open to the vacuum, or has no fan at all, it stays shut — so the supplied room keeps its air either way.

### How it decides

Every 10 ticks, on the server, the vent runs its own [[oxygen-sealing|sealer flood]] starting from itself and going out through every face, whatever state it is in. That measures every room around it as if they were already joined. Every running oxygen fan whose nozzle the flood reaches adds its capacity. The vent opens only if the result is a sealed space those fans can fill. Because the vent counts itself in its own flood and in a fan's flood once open, both see the same room size and it doesn't flip back and forth.

| Goggle status | Meaning |
|---|---|
| Open | Joined space is sealed and within capacity |
| Checking Rooms... | Flood still running |
| Closed: Room is Not Sealed! | Something beyond leaks |
| Closed: Rooms are Too Big! | Fans can't fill the joined space |
| Closed: No Oxygen Fan | No running fan reached |

### Redstone and Display Links

Like the Oxygen Detector it is made from, it watches the block **in front of its face** and outputs a full-strength signal on every side but the front while that block has breathable air (`powered`). A Create Display Link reading it shows *Vent Open* or *Vent Closed* (display source `createastronautics:vent_status`).

It is placed with the face pointing back at you (sneak to flip it) and turned with a wrench.
