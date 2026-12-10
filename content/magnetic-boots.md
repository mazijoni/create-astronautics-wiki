---
title: Magnetic boots
summary: The space suit boots' toggleable magnet for standing on ship decks in Deep Space's zero gravity.
section: Gameplay
order: 3
image: tex/brass_space_suit_boots.png
caption: Brass Space Suit Boots
infobox: Magnetic boots
infobox.Item: [[brass-space-suit|Brass Space Suit Boots]]
infobox.Key: **Z** (rebindable, *Toggle Magnetic Boots*)
infobox.Works_in: Deep Space only
infobox.HUD: "Magnet: ON" / "Magnet: OFF"
categories: Gameplay, Items
---

**Magnetic boots** are not a separate item: they are a mode of the [[brass-space-suit|Brass Space Suit Boots]]. In [[deep-space|Deep Space]], where gravity is zero, switching the magnet on lets a player walk on a ship's deck instead of floating off it.

## Use

Press **Z** (key binding *Toggle Magnetic Boots* in the *Create Astronautics* category) while wearing the boots in Deep Space. The client only asks the server to flip the state; the server allows it only if the boots are worn and the player is in Deep Space. Nothing else ever switches the magnet on or off — it is manual only.

While the magnet is on:

- Normal gravity is restored while the player is within **0.5 blocks** of a floor or ship deck below them.
- A small extra downward pull (0.05 blocks/tick²) applies when there is a surface within **1 block** below, so the player settles onto it.
- Further away from any surface, the player floats as usual.

"Below" works on moving Sable ships too: the check projects the ship's blocks into world space.

## Technical

- State: data attachment `createastronautics:magnetic_boots_active` (boolean, server-side only, not synced).
- Network: `MagneticBootsTogglePayload` (client → server).
- Classes: `magnetic.MagneticBootsNetworkHandler`, `magnetic.MagneticBootsEffectHandler`, `SupportSurface`.
- Ported from Create-Cosmonautics' anchor boots.
