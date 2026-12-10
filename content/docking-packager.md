---
title: Docking Packager
summary: A Create packager with a stock link built in that lets stock tickers order from a ship's vault while the ship is docked.
section: Blocks and items
order: 7
image: tex/docking_packager.png
caption: Docking Packager, linked
infobox: Docking Packager
infobox.ID: `createastronautics:docking_packager`
infobox.Block_entity: `createastronautics:docking_packager`
infobox.Based_on: Create Packager + Stock Link
infobox.Needs: A vault behind, a Simulated Docking Connector in front
infobox.Redstone: Ignored
categories: Blocks, Logistics
---

The **Docking Packager** joins a ship's storage to Create's logistics network only while the ship is docked. It is a Create packager with a stock link built in, meant to sit between a **vault** and a Simulated **Docking Connector**, typically on a ship.

## Setup

1. Put a vault (or other inventory) **behind** it and a Docking Connector **in front**. When a connector is already there, placing the packager faces it automatically.
2. Before placing it, right-click a Stock Ticker or Stock Link with it to tune it to that network, like a stock link.
3. On the station side, put a **Frogport or Postbox touching the other connector** (on any side but the one facing back).

## Behaviour

It only takes part in its network while the whole path exists: its connector is locked to another connector, and that other connector has a package port next to it.

| State | Effect |
|---|---|
| Docked, port present | Vault visible to stock tickers. Finished packages skip the connector's one-slot buffer and go straight into the far port; Create's routing takes over from there. |
| Docked, no port | Reports an empty inventory; refuses requests |
| Not docked / no connector | Same — stock tickers act as if the vault isn't there |

The "linked" texture lights up only when docked and ready. Unlike a normal packager it **ignores redstone**, since packaging the whole vault on a pulse would flood the frogport with unaddressed packages.

A frogport sitting on a docking connector keeps packages addressed to itself instead of pushing them back down into the connector (`FrogportBlockEntityMixin`). Funnels can pull packages out of the Docking Packager or push packages in to be unpacked into the vault, as with Create's own packager.

| Goggle status | |
|---|---|
| Needs a Docking Connector in front | |
| Not docked - vault hidden from Stock Tickers | |
| Docked, but no Frogport on the other connector | |
| Docked - vault available to Stock Tickers | |

## Recipe

Shapeless: packager + stock link.
