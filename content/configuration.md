---
title: Configuration
summary: Every option in the mod's common config file, with defaults and ranges.
section: Basics
order: 4
categories: Basics, Developers
---

Create Astronautics registers one **COMMON** config (`ModConfig.Type.COMMON`), defined in `com.createastronautics.config.Config`. NeoForge writes it as `config/createastronautics-common.toml`.

| Key | Default | Range | Meaning |
|---|---|---|---|
| `solidRocketBoosterThrust` | 700.0 | 0 – ∞ | Thrust a fully fuelled, unobstructed [[solid-rocket-booster]] applies to its Sable ship. A tuning value, not a calibrated figure. |
| `solidRocketBoosterFuelBlockBurnTicks` | 200 | 1 – 1,000,000 | How long a booster burns on each fuel block (200 ticks = 10 s). |
| `spaceTransitionHeight` | 20000.0 | 400 – 10,000,000 | Overworld Y above which ships and flying players move to [[deep-space|Deep Space]]. |
| `transitionSafeOffset` | 1000.0 | 16 – 1,000,000 | How far past the boundary a ship arrives after changing dimension, so it can't bounce back. |
| `earthGravity` | false | — | Whether the Earth pulls on ships in Deep Space like the other worlds. Off, the space around it is weightless. |
| `gravityWellRadii` | 4.0 | 0 – 100 | How far out (in radii from a world's centre) its gravity reaches in Deep Space. 0 turns the pull off. |
| `lowOrbitAltitude` | 0.5 | 0.01 – 10 | Height above a world's surface, as a fraction of its radius, that counts as low orbit on the [[deep-space#navigation-display|navigation display]]. |

## Reading config values from an addon

The values are `ModConfigSpec` entries and can be read from any mod once configs are loaded:

```java
double height = com.createastronautics.config.Config.SPACE_TRANSITION_HEIGHT.get();
```

Don't read them during mod construction — NeoForge only loads COMMON configs after registration.

## Values that are not configurable

Many numbers are constants in code. The most useful ones are listed in the articles they belong to: oxygen drain rates in [[life-support]], fan capacity in [[oxygen-fan]], fuel stack size in [[solid-rocket-booster]], and planet sizes and positions in [[solar-system]].
