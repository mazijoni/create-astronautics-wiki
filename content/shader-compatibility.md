---
title: Shader compatibility
summary: How the mod's custom sky feeds Iris shader packs - replaced sun/moon uniforms, four extra uniforms, dimension mapping, and the automatic pack patches.
section: Worlds
order: 5
categories: Worlds, Developers, Rendering
---

Create Astronautics draws its own sky — a real Sun, the planets and moons, and a star field — in the Overworld and in every dimension it adds. The Sun is **not** on vanilla's fixed east–west arc: every world has its own tilt and day length, and in Deep Space the Sun is wherever it really is. When **Iris** is installed, the mod feeds that sky into Iris so a pack's lighting and shadows match what the player sees.

The integration is optional (`createastronautics.iris.mixins.json`, `required: false`) and finds Iris's classes by name at runtime. Without Iris none of it loads. In the Nether and the End, Iris's own values are left alone.

## Dimensions for shader packs

| Dimension ID | Sky / effects ID | Air | Notes |
|---|---|---|---|
| `minecraft:overworld` | `minecraft:overworld` (replaced) | Yes, thinning toward space | Real Sun and Moon; the Moon isn't always opposite the Sun |
| `astronautics:moon` | `createastronautics:moon` | None | Black sky; the Earth lights the night |
| `astronautics:mercury` | `createastronautics:mercury` | None | Black sky |
| `astronautics:venus` | `createastronautics:venus` | Thick | |
| `astronautics:mars` | `createastronautics:mars` | Thin | Butterscotch sky |
| `astronautics:deep_space` | `createastronautics:deep_space` | None | Always day; no floor |

Unmapped dimensions fall back to the pack's Overworld programs. To give them their own, map them in `shaders/dimension.properties`:

```properties
dimension.world_moon = astronautics:moon
dimension.world_mars = astronautics:mars
dimension.world_space = astronautics:deep_space
```

Fog and sky colour are set per dimension, so reading `fogColor` / `skyColor` instead of a hard-coded blue gives the right sky everywhere.

## Replaced Iris values

In skies the mod draws, these come from the real Sun rather than the time of day:

- **`sunPosition`** — points at the visible Sun.
- **`moonPosition`** — points at whatever lights the night (the Moon over the Earth, the Earth over the Moon); elsewhere, or when that body is below the horizon, the point opposite the Sun.
- **`shadowLightPosition`** — whichever of those two is lighting the world. It switches when the Sun goes below the horizon.
- **The shadow map** — cast from that same light.
- **`sunAngle`** — remapped so packs that build a sun from `sunAngle` + `sunPathRotation` put it at the real Sun's height and side. In Deep Space it never drops below a slight positive elevation.

**For compatibility, build lighting from `sunPosition` / `shadowLightPosition`, not from `worldTime`, `sunAngle` or an assumed east–west arc.**

## Extra uniforms

Four per-frame `float` uniforms are added to every program:

| Uniform | Range | Meaning |
|---|---|---|
| `createastronautics_air` | 0 – 1 | Atmosphere between camera and space: 1 near the Overworld's ground (and anywhere the mod doesn't draw the sky), thinning to 0 in space; 0 on the Moon, Mercury and in Deep Space. Scale sky colour, sun glow, light shafts, aerial fog and sky ambient by it. |
| `createastronautics_nightTint` | 0 – 1 | How much of the pack's own night-light colour to keep: 1 in the Overworld, 0.2 elsewhere. |
| `createastronautics_sunShows` | 0 or 1 | 0 when a planet is in front of the Sun (Deep Space only). Multiply lens flare and glare by it — planets aren't geometry, so depth tests won't hide the Sun. |
| `createastronautics_noFloor` | 0 or 1e7 | Blocks to add below the world's bottom. Non-zero only in Deep Space. Add it wherever the pack fades to black near `bedrockLevel` or the void. |

```glsl
uniform float createastronautics_air;
uniform float createastronautics_sunShows;
```

Iris leaves an unset uniform at **0**, so without the mod `createastronautics_air` would read as "no air anywhere". Gate its use behind a pack option (e.g. `#define CREATE_ASTRONAUTICS`).

## How the sky is drawn

The Sun, planets and stars are textured sky geometry and go through `gbuffers_skytextured`. Packs should not draw their own stars or sun/moon disc in these dimensions, should not fade the sky below the horizon (space has none), and should not dim or desaturate textured sky objects at night.

## Automatic pack patches

So older packs look reasonable, Iris's in-memory copy of a pack is adjusted as it loads; nothing on disk changes.

- **Default options** in a `settings.glsl` that has them: `DESATURATION` off, `SKY_VANILLA` on, `USE_FOG_COLOR` on, `STARS` off, `SUN_MOON_GROUND` off. Player choices in the pack menu still win.
- **BSL-style code** is rewritten: the time-of-day sun becomes `sunPosition` / `shadowLightPosition`, and the extra uniforms are multiplied into sky colour, sun glow, light shafts, lens flare, bedrock fade and day/night light colours. Programs containing `#define END` are skipped.
- **Sky phase**: in BSL-like packs, sky objects are drawn in Iris's `SUN` phase so the pack doesn't blend them away.

Classes: `client.compat.iris.IrisSkyLights`, `ShaderDefaults`, `ShaderSunPatch` and the mixins in `client.compat.iris.mixin`.
