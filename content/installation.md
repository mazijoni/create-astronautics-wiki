---
title: Installation
summary: Which mods and versions you need to run Create Astronautics, and how to build it from source.
section: Basics
order: 2
categories: Basics
---

Create Astronautics is a NeoForge mod for Minecraft **1.21.1**. It must be installed on both the client and the server.

## Required mods

| Mod | Version | Why |
|---|---|---|
| NeoForge | 21.1.244 or newer | Mod loader |
| Create | 6.0 or newer | Machinery, casings, fans, goggles |
| Create Aeronautics | any (built against 1.3.0) | Ships; bundles **Simulated** |
| Sable | any (built against 2.0.3) | Ship physics |
| GeckoLib | 4.0 or newer | Space suit model |

Simulated ships inside the Create Aeronautics jar, so it does not need to be installed separately, but the mod lists it as a dependency.

## Optional mods

- **Iris** — shader packs. The mod feeds its own Sun, Moon and sky into Iris; see [[shader-compatibility]].
- **JEI** and **Jade** are used in the developer run configuration to inspect recipes and blocks; they are not required.

## Building from source

```bash
git clone https://github.com/mazijoni/create-astronautics
cd create-astronautics
./gradlew build          # jar ends up in build/libs/
./gradlew runClient      # dev client; -PquickPlay="New World" opens that save directly
```

The build uses NeoForge's ModDevGradle with Parchment mappings, targets Java 21, and pulls Create, Aeronautics and Sable from the Modrinth Maven plus Create's, Sable's and GeckoLib's own Mavens. To make the mod available to an addon project, run `./gradlew publishToMavenLocal`; see [[developer-guide]].

## First steps

Once installed, read [[getting-to-space]]. The mod adds a creative tab called **Astronautics Blocks** for terrain and building blocks; machines and gear appear under an **Astronautics** section inside the shared **Create Simulated** tab.
