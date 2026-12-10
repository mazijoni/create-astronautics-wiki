---
title: API reference
summary: The public classes, static methods, constants and registry holders an addon is most likely to call, grouped by system, with signatures.
section: Developers
order: 2
categories: Developers
---

*There is no dedicated API package; this lists the public members that are useful to addons. All classes are under `com.createastronautics`. Signatures are from version 0.4.17.*{.hatnote}

## Core

### `CreateAstronautics`

| Member | Description |
|---|---|
| `static final String MODID = "createastronautics"` | Mod ID |
| `static ResourceLocation id(String path)` | `createastronautics:<path>` |
| `static final Logger LOGGER` | Mod logger |

### `ModDimensions`

| Member | Description |
|---|---|
| `ResourceKey<Level> MOON, DEEP_SPACE, MERCURY, VENUS, MARS` | Dimension keys, namespace `astronautics` |
| `static boolean isAirless(ResourceKey<Level>)` | True for all five of the mod's dimensions |
| `static float gravityScale(ResourceKey<Level>)` | 0 Deep Space, 1/6 Moon, 0.378 Mercury, 0.904 Venus, 0.379 Mars, 1 elsewhere. Applied to non-living things; players get it through an attribute modifier |

### `config.Config`

`ModConfigSpec` values: `SOLID_ROCKET_BOOSTER_THRUST`, `SOLID_ROCKET_BOOSTER_FUEL_BLOCK_BURN_TICKS`, `SPACE_TRANSITION_HEIGHT`, `TRANSITION_SAFE_OFFSET`, `EARTH_GRAVITY`, `GRAVITY_WELL_RADII`, `LOW_ORBIT_ALTITUDE`. See [[configuration]].

## Life support

### `PlayerEnvironmentHandler`

An `@EventBusSubscriber` on the game bus.

| Member | Description |
|---|---|
| `static boolean hasOxygen(Level, BlockPos)` | Air to breathe here: true in any dimension with an atmosphere, otherwise only inside a fan-supplied sealed room |
| `static boolean isWearingFullSpaceSuit(Player)` | All four Brass Space Suit pieces equipped (the exact items) |
| `static final ResourceKey<DamageType> VACUUM_DAMAGE` | `createastronautics:vacuum` |

Event handlers (`onPlayerTick`, `onLevelTick`, `onEntityJoinLevel`, `onLivingBreathe`, `onLivingDrown`, `onLivingFall`) are public because NeoForge needs them to be; don't call them.

### `block.OxygenFanRegistry`

Every loaded oxygen fan, by dimension. Answers live, per position.

| Member | Description |
|---|---|
| `static boolean isOxygenated(Level, BlockPos)` | Inside any fan's active sealed room |
| `static @Nullable OxygenFanBlockEntity findSupplier(Level, BlockPos)` | A fan keeping this position breathable |
| `static void register / unregister(Level, OxygenFanBlockEntity)` | Called by fans themselves |

### `block.OxygenSealer`

The flood-fill room checker. Can be instantiated and run by an addon block that needs its own room check (the Smart Vent does this).

| Member | Description |
|---|---|
| `boolean processSeal(Level, BlockPos origin, int maximumSealed)` | Call once per tick; returns true when a flood just finished |
| `boolean isSealed()`, `hasLeak()`, `isTooBig()`, `isSealInProgress()` | Last result |
| `boolean contains(BlockPos)` | Position is in the sealed set |
| `int getSealedBlockCount()`, `getEnclosedBlockCount()`, `getExtraVolume()` | Sizes |
| `float getProgress(int maximumSealed)` | 0–1 of the current flood |
| `@Nullable BlockPos getBreachPos()`, `@Nullable Direction getBreachDirection()` | Where a previously sealed room broke |
| `void reset()` | Forget everything |
| `static boolean isAirOccluded(BlockGetter, BlockPos from, BlockPos to, Direction)` | Air can't cross from `from` into `to` |
| `static boolean isFaceOccluded(BlockGetter, BlockPos, Direction, boolean source)` | One block's face closes |
| `protected int extensionCapacity(Level, BlockPos)` | Override: extra capacity found at a position (default 0) |
| `protected boolean isBlocked(Level, BlockPos from, BlockPos to, Direction)` | Override: custom passability |

### `block.OxygenFanBlockEntity` (extends Create's `EncasedFanBlockEntity`)

| Member | Description |
|---|---|
| `static final int TANK_CAPACITY_MB = 1000` | |
| `static final float BREATHING_DRAIN_MB = 0.05f` | Per breathing creature per tick |
| `boolean isSupplying(BlockPos)` | Position is in this fan's active room |
| `void drainOxygen(float mb)` | Charge an oxygen cost to the fan |
| `@Nullable IFluidHandler getFluidHandler(@Nullable Direction)` | Fill-only, port side only |
| `static int capacityAtNozzle(Level, BlockPos, @Nullable OxygenFanBlockEntity except)` | Capacity of a running fan whose nozzle is at that position |

## Propulsion

### `block.SolidRocketBoosterBlockEntity`

Extends Create's `SmartBlockEntity`, implements Sable's `BlockEntityPropeller`. `FUEL_STACK_HEIGHT = 4`; `getBlockDirection()` is the nozzle; `getScaledThrust()` is config thrust × efficiency and ignores airflow; `isActive()`.

### `block.SolidRocketBoosterBlock`

States `FACING` (nozzle) and `POWERED`.

## Space

### `space.CelestialBody` (record)

| Member | Description |
|---|---|
| `EARTH, MOON, MERCURY, VENUS, MARS`, `List<CelestialBody> ALL` | The worlds |
| `Vec3 SUN`, `double SUN_HALF_SIZE` | The Sun's position and size |
| `name()`, `dimension()`, `centre()`, `halfSize()`, `surfaceScale()` | Record components |
| `static @Nullable CelestialBody byDimension(ResourceKey<Level>)` | |
| `static Vec3 totalGravityAt(Vec3)` | Sum of all pulls at a Deep Space point (blocks/s²) |
| `boolean contains(Vec3, SkyTime)`, `double altitude(Vec3, SkyTime)`, `boolean inLowOrbit(Vec3, SkyTime)` | Position tests |
| `boolean blocks(Vec3 from, Vec3 to, SkyTime)` | Line of sight blocked by this world |
| `Vec3 arrivalFor(Vec3, SkyTime)`, `Vec3 departureFor(Vec3 surfacePos, double clearance, SkyTime)` | Deep Space ↔ surface coordinates |
| `double surfaceGravity()`, `boolean pulls()`, `Vec3 gravityAt(Vec3)`, `double orbitSpeed(Vec3)` | Gravity |
| `double exitHeight()`, `long dayLength()`, `double localDayTime(double)`, `long dayNumber(long)`, `long dayTimeFor(long day, long localTime)`, `double timeOfDay(SkyTime)` | Time and travel |
| `Vector3d axis()`, `Quaterniond orientation(SkyTime)`, `Quaterniond skyFrame(double x, double z, SkyTime)`, `ResourceLocation texture()`, `Component displayName()` | Rendering helpers |

### `space.SkyTime` (record `gameTime, dayTime, partialTick`)

`static SkyTime of(Level, float partialTick)` — pass 0 on the server. `static double overworldTimeOfDay(double dayTime)`.

### `space.Spin` (record `axialTilt, dayLength`)

Constants `SUN, EARTH, MOON, MERCURY, VENUS, MARS`.

### `space.SubLevelWarper`

| Member | Description |
|---|---|
| `static int warpSubLevel(ServerSubLevel, Level dimension)` | Move a Sable ship and everything connected to it to another dimension; returns how many ships moved |
| `static int warpSubLevel(ServerSubLevel, Level dimension, Vector3d position)` | …at a given position |

### `space.fixer.BlockEntityRegistry`

NBT fixers for ship transfer. See [[ship-transfer]].

## Player gear

### `magnetic.MagneticBootsNetworkHandler`

`static boolean isActive(Player)`, `static boolean canActivate(Player)` (boots worn and in Deep Space), `static void setActive(ServerPlayer, boolean)`.

### `SupportSurface`

`static boolean isNear(Entity, double tolerance)` — a floor or Sable ship deck within `tolerance` below the entity.

## Registries

| Class | Holds |
|---|---|
| `block.ModBlocks` | `DeferredBlock`s, e.g. `ModBlocks.OXYGEN_FAN`, plus `TITANIUM_SET` (`BlockSetType`) |
| `item.ModItems` | `DeferredItem`s, e.g. `ModItems.BRASS_SPACE_SUIT_CHESTPLATE`; `OXYGEN_TANK_CAPACITY_MB = 6000` |
| `block.ModBlockEntities` | `SOLID_ROCKET_BOOSTER`, `OXYGEN_FAN`, `REDSTONE_REGULATOR`, `SMART_VENT`, `DOCKING_PACKAGER` |
| `block.ModBlockTags` | `BLOCKS_AIR`, `AIR_PASSES_THROUGH`, `SOLID_ROCKET_FUEL`, `EXHAUST_PASSES_THROUGH`, `EXHAUST_PROOF` |
| `fluid.ModFluids`, `fluid.ModFluidTypes` | `OXYGEN`, `OXYGEN_FLOWING`; fluid type `OXYGEN` |
| `fluid.ModDataComponents` | `OXYGEN_CONTENT` (`SimpleFluidContent`) |
| `magnetic.ModAttachments` | `MAGNETIC_BOOTS_ACTIVE` (`Boolean`) |
| `particle.ModParticleTypes` | `ROCKET_PLUME`, `OXYGEN_MIST` |
| `advancement.ModCriteriaTriggers` | `OXYGENATED_ROOM` |
| `block.ModDisplaySources` | `OXYGEN_STATUS`, `VENT_STATUS` |

All IDs are listed in [[registry-ids]].

## Example: reading a suit's oxygen

```java
ItemStack chest = player.getItemBySlot(EquipmentSlot.CHEST);
int mb = chest.getOrDefault(ModDataComponents.OXYGEN_CONTENT.get(), SimpleFluidContent.EMPTY).getAmount();
int secondsLeft = mb * 6 / 20; // 1 mB per 6 ticks
```

## Example: a machine that only runs in breathable air

```java
@Override
public void tick() {
    super.tick();
    if (level != null && !PlayerEnvironmentHandler.hasOxygen(level, worldPosition.above())) {
        return; // combustion needs air
    }
    // ...
}
```
