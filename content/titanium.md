---
title: Titanium
summary: Carbon dust, titanium ingots and titanium casing, plus the blocks made from them - encased shafts, cogwheels and pipes, the sliding door and trapdoor.
section: Blocks and items
order: 4
image: tex/titanium_ingot.png
caption: Titanium Ingot
infobox: Titanium
infobox.Ingot: `createastronautics:titanium_ingot`
infobox.Made_by: Superheated mixing
infobox.Ingredients: 2 iron ingots, quartz, carbon dust
infobox.Casing: `createastronautics:titanium_casing`
infobox.Item_tag: `#c:ingots/titanium` (used by recipes)
categories: Items, Blocks, Materials
---

**Titanium** is the mod's crafting metal, used for casings, vents and airlock doors.

## Making it

1. **Carbon Dust** — crush coal with Create's crushing wheels; 40 % chance per coal.
2. **Titanium Ingot** — mix 2 iron ingots, 1 quartz and 1 carbon dust in a basin over a **superheated** blaze burner.
3. **Titanium Casing** — apply a titanium ingot to a stripped log or stripped wood (item application, like Create's other casings).

Recipes use the `#c:ingots/titanium` tag, so titanium from other mods works too.

## Titanium Casing

A Create casing block with connected textures. A wrench does nothing to it; sneak-wrenching picks it up. Unlike Create's wooden-core casings it is solid metal: iron-block hardness and sound, and it needs an **iron pickaxe**.

## Encased blocks

Right-click a Create **shaft**, **cogwheel**, **large cogwheel** or **fluid pipe** with Titanium Casing to encase it:

| Block | ID |
|---|---|
| Titanium Encased Shaft | `titanium_encased_shaft` |
| Titanium Encased Cogwheel | `titanium_encased_cogwheel` |
| Titanium Encased Large Cogwheel | `titanium_encased_large_cogwheel` |
| Titanium Encased Fluid Pipe | `titanium_encased_fluid_pipe` |

They are built from Create's own block classes and join Create's own block entity types, so they spin, flow and render exactly like the andesite, brass and copper versions, and drop only what was encased.

## Titanium Door and Trapdoor

- **Titanium Door** (`titanium_door`) is a Create **sliding door**: it slides into the wall, pairs into double doors, and works on moving contraptions, like Create's train and brass doors. Recipe `TT` / `GG` / `TT` (titanium, colourless glass).
- **Titanium Trapdoor** (`titanium_trapdoor`), two per craft: `TGT` / `TTT`.

Both use iron sounds but **open by hand** — "an airlock you need a lever for every time is just a chore". Closed, both seal a room like any full face; see [[oxygen-sealing]]. They use the block set type `createastronautics:titanium`.

## Titanium Vents

See [[smart-titanium-vent]].
