---
title: Developer guide
summary: How to set up a NeoForge addon project that depends on Create Astronautics, with build.gradle, neoforge.mods.toml and first code examples.
section: Developers
order: 1
categories: Developers
---

*New to the mod? Read [[create-astronautics]] first. For individual classes see [[api-reference]].*{.hatnote}

Create Astronautics has **no separate API package and fires no custom events**. Addons use its public classes and static methods directly, extend its block tags and data files, and register NBT fixers for ship transfer. This page shows how to set that up.

## What an addon can do

| Goal | How | Article |
|---|---|---|
| New rocket fuel, launch-pad blocks, heat-proof blocks | Add blocks to tags | [[datapacks-and-tags]] |
| Blocks that let air through / always seal | Add blocks to tags | [[datapacks-and-tags]] |
| An oxygen source (electrolyser, recipe…) | Produce `createastronautics:oxygen` fluid | [[brass-space-suit#oxygen]] |
| React to vacuum / breathable air | `PlayerEnvironmentHandler.hasOxygen`, `OxygenFanRegistry` | [[api-reference]] |
| Machines that work on ships across dimensions | Register NBT fixers | [[ship-transfer]] |
| Change Sable gravity / pressure per dimension | Override `dimension_physics` JSON | [[datapacks-and-tags]] |
| New planets, new suits | Not supported without code changes to the mod | [[extension-points]] |

## 1. Get the mod onto your classpath

The mod is not on a public Maven. Publish it to your local Maven repository from a checkout of the source:

```bash
git clone https://github.com/mazijoni/create-astronautics
cd create-astronautics
./gradlew publishToMavenLocal
# -> ~/.m2/repository/com/createastronautics/createastronautics/0.4.17/
```

The coordinates come from `gradle.properties`: group `com.createastronautics`, artifact `createastronautics`, version = `mod_version`.

## 2. build.gradle

Use NeoForge's ModDevGradle like the mod does, and copy the four repositories from its `build.gradle` so Create, Aeronautics, Simulated and Sable resolve:

```groovy
repositories {
    mavenLocal()
    maven { url = "https://api.modrinth.com/maven" }                       // Create, Aeronautics, Sable
    maven { url = "https://maven.createmod.net/" }                         // Flywheel, Catnip, Ponder
    maven { url = "https://maven.ryanhcode.dev/releases" }                 // Sable companion module
    maven { url = "https://dl.cloudsmith.io/public/geckolib3/geckolib/maven/" }
}

dependencies {
    implementation "com.createastronautics:createastronautics:0.4.17"

    // Same versions Create Astronautics is built against
    compileOnly "maven.modrinth:create:6.0.10+mc1.21.1"
    localRuntime "maven.modrinth:create:6.0.10+mc1.21.1"
    compileOnly "maven.modrinth:create-aeronautics:1.3.0+mc1.21.1"
    localRuntime "maven.modrinth:create-aeronautics:1.3.0+mc1.21.1"
    compileOnly "maven.modrinth:sable:2.0.3+mc1.21.1"
    localRuntime "maven.modrinth:sable:2.0.3+mc1.21.1"
    compileOnly("dev.simulated_team.simulated:simulated-neoforge-1.21.1:1.3.0") { transitive = false }
    localRuntime("dev.simulated_team.simulated:simulated-neoforge-1.21.1:1.3.0") { transitive = false }
    compileOnly "dev.ryanhcode.sable-companion:sable-companion-common-1.21.1:1.6.0"
    implementation "software.bernie.geckolib:geckolib-neoforge-1.21.1:4.7.2"
}

configurations { runtimeClasspath.extendsFrom localRuntime }
```

Target Minecraft 1.21.1, NeoForge 21.1.244+, Java 21. If you only need the mod's classes and not Create's, the Create/Aeronautics lines can be `localRuntime` only.

## 3. neoforge.mods.toml

```toml
[[dependencies.youraddon]]
    modId = "createastronautics"
    type = "required"
    versionRange = "[0.4.17,)"
    ordering = "AFTER"
    side = "BOTH"
```

Also depend on `create`, `aeronautics` and `sable` if you use them directly.

## 4. First code

**Is a position breathable?**

```java
import com.createastronautics.PlayerEnvironmentHandler;

if (!PlayerEnvironmentHandler.hasOxygen(level, pos)) {
    // vacuum here: no atmosphere, and not inside a fan-supplied sealed room
}
```

**Is this one of the mod's worlds, and how strong is gravity there?**

```java
import com.createastronautics.ModDimensions;

boolean airless = ModDimensions.isAirless(level.dimension());
float g = ModDimensions.gravityScale(level.dimension()); // 1.0 = Overworld
boolean inSpace = level.dimension() == ModDimensions.DEEP_SPACE;
```

**Make your block entity survive a ship's trip to space** — if it stores a `BlockPos` as an int array under `"Target"`:

```java
@SubscribeEvent
static void commonSetup(FMLCommonSetupEvent event) {
    event.enqueueWork(() -> com.createastronautics.space.fixer.BlockEntityRegistry
            .publishPosFixer("youraddon", "my_machine", Set.of("Target")));
}
```

See [[ship-transfer]] for every fixer type.

**Burn your own block as rocket fuel** — `data/createastronautics/tags/block/solid_rocket_fuel.json` in your mod:

```json
{ "replace": false, "values": ["youraddon:rocket_propellant_block"] }
```

## 5. Testing

`./gradlew runClient` in your addon. Useful commands:

- `/execute in astronautics:moon run tp @s 0 200 0` — jump to a world.
- `/astronautics_move_ship astronautics:deep_space` — move the ship you're standing on (op level 2).

Put JEI and Jade in `localRuntime` to inspect recipes and blocks while iterating, as the mod does.

## Things to know

- **Mod ID vs dimension namespace:** blocks and items are `createastronautics:…`, dimensions are `astronautics:…`.
- **Internal classes may change.** Everything is `public` because Java needs it to be, not because it's a stable API. Pin the version you build against.
- **Create's Registrate types are not on the compile classpath.** The mod looks up Create blocks and block entity types by ID (see `TitaniumEncasing`); addons that hit the same issue can do the same.
- **Jar-in-jar classes** from Aeronautics (e.g. its `GustEntity`) are reached by reflection in the mod; Simulated and the Sable companion module need their own Maven coordinates to compile against, as above.
