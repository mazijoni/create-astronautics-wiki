---
title: Life support
summary: Suffocation in a vacuum, suit oxygen, breathable rooms, reduced gravity and fall damage, and what the vacuum does to fire, water and plants.
section: Gameplay
order: 1
categories: Gameplay, Life support
---

Every dimension the mod adds is **airless** for breathing purposes: Deep Space, the Moon, Mercury, Venus and Mars. (Venus and Mars have atmospheres, but of carbon dioxide; as far as lungs, torches and grass go they count as none.) Most of the survival rules live in `PlayerEnvironmentHandler`.

## Breathing

A creature breathes normally if any of these is true:

1. It is in a dimension with air (the Overworld, the Nether, the End, any other mod's dimension).
2. It is inside a room an [[oxygen-fan|Oxygen Fan]] is keeping breathable. See [[oxygen-sealing]].
3. It is a player wearing the **complete** [[brass-space-suit|Brass Space Suit]] and the chestplate's tank is not empty.
4. It is **undead** or a **skeleton** (`#minecraft:undead`, `#minecraft:skeletons`) — they don't breathe.
5. Its head is underwater — that is ordinary drowning, handled by vanilla.

Creative and spectator players are never affected.

Otherwise, the creature **suffocates immediately**: the vacuum skips vanilla's 15-second air-bubble countdown and starts dealing damage at drowning's usual rate of about once a second. Damage is dealt as the custom damage type `createastronautics:vacuum`, which carries the same tags as drowning (bypasses armour, no knockback) but has its own death message, no bubble particles, and the plain hurt sound. This applies to players and every mob.

### Oxygen use

| Who | Rate | Notes |
|---|---|---|
| Player in a full suit, outside a sealed room | 1 mB every 6 ticks (1 bucket per 5 minutes) | Chestplate holds 6,000 mB = 30 minutes |
| Any creature breathing in a sealed room | 0.05 mB per tick, taken from the fan supplying it | On top of the room's own upkeep |
| Sealed room upkeep | 0.0015 mB per sealed block per tick | See [[oxygen-fan]] |

The suit does not drain while you stand in a sealed room.

### HUD

- A **MM:SS countdown** of suit oxygen sits just right of the hotbar.
- When you are suffocating *without* a suit, the screen shows vanilla's powder-snow frost vignette. It is only a visual cue — it does not slow you or add freeze damage. With the suit on but an empty tank you still suffocate, but without the frost.

## Gravity

| Dimension | Gravity (× Overworld) | Player fall damage |
|---|---|---|
| Deep Space | 0 | None |
| Moon | 1/6 | None |
| Mercury | 0.378 | None |
| Mars | 0.379 | None |
| Venus | 0.904 | Normal |

Players get gravity through an attribute modifier (`createastronautics:planetary_gravity` on `minecraft:gravity`); fall damage is cancelled with a second modifier (`createastronautics:planetary_fall_damage`) wherever gravity is at or below half the Overworld's. Mobs, items, arrows, falling blocks and particles get the same gravity scale through mixins; **mobs never take fall damage** in any airless dimension, Venus included.

In Deep Space, a player with [[magnetic-boots]] switched on gets normal gravity back while standing within half a block of a floor or ship deck.

Sable ships get their own per-dimension gravity from `data/createastronautics/dimension_physics/*.json`; see [[datapacks-and-tags]].

## The vacuum and the world

Twice a second (every 10 ticks), the mod sweeps a box 25 × 17 × 25 blocks around each player in an airless dimension. Positions inside a sealed room are skipped.

| Block | Becomes | Condition |
|---|---|---|
| Fire | Removed | — |
| Torch / wall torch | [[burnt-torch|Burnt Torch]] | — |
| Campfire (lit) | Unlit campfire | Soul campfires are left alone |
| Candles (lit) | Unlit | — |
| Grass block | Dirt | Unless a face touches a sealed room's air |
| Water | Ice | Only at Y 40 and above |
| Lava | Obsidian | Only at Y 40 and above |

Soul torches and soul campfires keep burning. One fire-extinguish sound plays per player per sweep if anything went out. Deep pools below Y 40 are treated as insulated by the rock above them.

**Weather:** lightning bolts are cancelled in airless dimensions. Rain and snow are suppressed through the biomes (`has_precipitation: false`, and the Moon's temperature is set just warm enough that snow and ice never form).

**Sound:** with no air to carry it, sound is muffled (quieter and lower-pitched) on the Moon and silent in Deep Space.

## Beds

On the Moon and the planets, beds work as in the Overworld: they set your spawn and let you sleep through *that world's* night, waking at its next sunrise. In Deep Space there is nowhere to sleep; using a bed on a ship there shows a message instead of exploding.

## For developers

- `PlayerEnvironmentHandler.hasOxygen(Level, BlockPos)` — whether there's air to breathe at a position (true anywhere with an atmosphere, otherwise only in a sealed room).
- `PlayerEnvironmentHandler.isWearingFullSpaceSuit(Player)` — all four suit pieces worn.
- `ModDimensions.isAirless(ResourceKey<Level>)` and `ModDimensions.gravityScale(ResourceKey<Level>)`.
- `PlayerEnvironmentHandler.VACUUM_DAMAGE` — the damage type key.

See [[api-reference]].
