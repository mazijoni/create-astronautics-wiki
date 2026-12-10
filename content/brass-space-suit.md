---
title: Brass Space Suit
summary: Four-piece GeckoLib armour set; worn complete with oxygen in the chestplate it lets you breathe in a vacuum. Also covers the oxygen fluid and bucket.
section: Blocks and items
order: 3
image: tex/brass_space_suit_helmet.png
caption: Brass Space Suit Helmet
infobox: Brass Space Suit
infobox.Pieces: Helmet, Brass Space Suit (chestplate), Leggings, Boots
infobox.Armour: 2 / 6 / 5 / 2
infobox.Durability_multiplier: 15
infobox.Oxygen_tank: 6,000 mB in the chestplate (30 min)
infobox.Drain: 1 mB per 6 ticks
infobox.Model: Animated GeckoLib model
infobox.Data_component: `createastronautics:oxygen_content`
categories: Items, Armour, Life support
---

The **Brass Space Suit** is the mod's spacesuit. Wearing **all four pieces** with oxygen left in the chestplate lets a player breathe on the Moon, in Deep Space and on the planets.

## Pieces

| Piece | ID | Armour | Recipe |
|---|---|---|---|
| Brass Space Suit Helmet | `brass_space_suit_helmet` | 2 | `AAA` / `A A` / `BCB` — amethyst shard, brass ingot, brass casing |
| Brass Space Suit | `brass_space_suit_chestplate` | 6 | `B B` / `DCD` / `DAD` — brass ingot, copper backtank, brass casing, amethyst shard |
| Brass Space Suit Leggings | `brass_space_suit_leggings` | 5 | `DDD` / `B B` / `B B` — brass casing, brass ingot |
| Brass Space Suit Boots | `brass_space_suit_boots` | 2 | `B B` / `A A` — brass ingot, amethyst shard |

The boots double as [[magnetic-boots]] in Deep Space.

## Oxygen

Only the chestplate carries oxygen. It stores it as the data component `createastronautics:oxygen_content` (a `SimpleFluidContent`) and shows a fill bar in the inventory.

- **Capacity:** 6,000 mB (6 buckets).
- **Drain:** 1 mB every 6 ticks while the full suit is worn in an airless dimension, outside a sealed room, in survival or adventure mode. That is one bucket per 5 minutes and **30 minutes** for a full tank.
- **Filling:** the chestplate exposes NeoForge's item fluid-handler capability (`OxygenTankFluidHandler`) and accepts only oxygen, so anything that fills fluid-container items can fill it.
- The remaining time is shown as a MM:SS counter beside the hotbar.

With the tank empty you suffocate exactly as without a suit, but the frost vignette doesn't show — the suit still keeps out the cold. See [[life-support]].

### The oxygen fluid

| | |
|---|---|
| Fluid | `createastronautics:oxygen` (source), `createastronautics:oxygen_flowing` |
| Fluid type | `createastronautics:oxygen`, density −1 (lighter than air) |
| Bucket | `createastronautics:oxygen_bucket`, stacks to 1 |

Because its density is negative, Create fluid tanks fill with oxygen **from the top down**. Oxygen has no world block: an Oxygen Bucket never places anything, but works with Create tanks and pipes through the fluid capability. No recipe in the mod produces oxygen yet; see [[extension-points]].

## Rendering

Each piece is rendered by GeckoLib (`BrassSpaceSuitArmorItem`, `BrassSpaceSuitArmorModel`) instead of vanilla's flat armour layers. The helmet's glass visor is a separate see-through overlay (`BrassSpaceSuitHelmetLayer`) using Create's baked-mesh rendering. The design is adapted from Northstar-Redux's space suit.

## For developers

`PlayerEnvironmentHandler.isWearingFullSpaceSuit(Player)` checks all four slots against the mod's items. Suits from other mods are not recognised; see [[extension-points]].
