---
title: Registry IDs
summary: Complete list of every ID the mod registers - blocks, items, block entities, fluids, dimensions, biomes, data components, attachments, particles, triggers, display sources, payloads, key bindings, creative tabs.
section: Developers
order: 5
categories: Developers
---

Mod ID: `createastronautics`. Dimensions use `astronautics`. Everything below is `createastronautics:` unless shown otherwise.

## Blocks (and their items)

`moon_dust`, `lunar_stone`, `lunar_cobblestone`, `moon_slate`, `moon_cobbled_slate`, `lunar_gravel`, `lunar_andesite`, `moonstone_block`, `pointed_moonstone`, `moon_coal_ore`, `moon_slate_coal_ore`, `moon_iron_ore`, `moon_slate_iron_ore`, `moon_crystallite_ore`, `moon_slate_crystallite_ore`, `solid_rocket_booster`, `oxygen_fan`, `oxygen_detector`, `redstone_regulator`, `titanium_casing`, `titanium_vent`, `smart_titanium_vent`, `docking_packager`, `titanium_door`, `titanium_trapdoor`, `burnt_torch`

**Blocks without their own item:** `burnt_wall_torch` (placed from `burnt_torch`), `titanium_encased_shaft`, `titanium_encased_cogwheel`, `titanium_encased_large_cogwheel`, `titanium_encased_fluid_pipe`.

## Items only

`crystallite`, `carbon_dust`, `titanium_ingot`, `oxygen_bucket`, `brass_space_suit_helmet`, `brass_space_suit_chestplate`, `brass_space_suit_leggings`, `brass_space_suit_boots`

## Aliases (old IDs)

`moon_astrium_ore` → `moon_crystallite_ore`; `moon_slate_astrium_ore` → `moon_slate_crystallite_ore`; `astrium` → `crystallite`; `dead_grass` → `minecraft:dirt`.

## Everything else

| Registry | IDs |
|---|---|
| Block entity types | `solid_rocket_booster`, `oxygen_fan`, `redstone_regulator`, `smart_vent`, `docking_packager` |
| Fluids | `oxygen`, `oxygen_flowing` |
| Fluid types | `oxygen` |
| Armour materials | `brass_space_suit` |
| Block set types | `createastronautics:titanium` |
| Data components | `oxygen_content` (`SimpleFluidContent`) |
| Attachment types | `magnetic_boots_active` (`Boolean`, server-only) |
| Particle types | `rocket_plume`, `oxygen_mist` |
| Criterion triggers | `oxygenated_room` |
| Display sources (Create) | `oxygen_status`, `vent_status` |
| Density function types | `crater_field` |
| Features | `crater_material`, `moonstone_cluster` |
| Creative tabs | `planet_blocks` (*Astronautics Blocks*); plus section `astronautics` in `simulated:group` |
| Damage types (data) | `vacuum` |
| Network payloads | `magnetic_boots_toggle` (client → server), `seamless_transition` (server → client) |
| Attribute modifiers | `planetary_gravity` (on `minecraft:gravity`), `planetary_fall_damage` (on `minecraft:fall_damage_multiplier`) |
| Key binding | `key.createastronautics.toggle_magnetic_boots` (default Z), category `key.categories.createastronautics` |
| Commands | `/astronautics_move_ship <dimension>` (op level 2) |

## Dimensions and dimension types

| Dimension | Dimension type | Biome | Sky effects |
|---|---|---|---|
| `astronautics:deep_space` | `deep_space_type` | `minecraft:the_void` | `deep_space` |
| `astronautics:moon` | `moon_type` | `moon` | `moon` |
| `astronautics:mercury` | `mercury_type` | `mercury` | `mercury` |
| `astronautics:venus` | `venus_type` | `venus` | `venus` |
| `astronautics:mars` | `mars_type` | `mars` | `mars` |

The mod also replaces the Overworld's sky effects (`minecraft:overworld`).

## Mixin configs

- `createastronautics.mixins.json` (required): Sable plot accessors, Deep Space void protection, entity gravity, level time and `/time`, creative tab layout, logistics (stock link gating, frogport on docking connector); client: loading-screen suppression, client biome, particle gravity, creative screen banners.
- `createastronautics.iris.mixins.json` (optional): Iris celestial uniforms, extra uniforms, shader source patching, shadow matrices, pack file reading.

The access transformer is `META-INF/accesstransformer.cfg`.
