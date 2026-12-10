---
title: Ship transfer and NBT fixers
summary: How Sable ships are rebuilt in another dimension, and how to register NBT fixers so your block entities' stored positions and ship UUIDs stay valid after the move.
section: Developers
order: 3
categories: Developers, Space travel
---

When a ship crosses into another dimension ([[getting-to-space]]), it is not teleported — it is **saved and rebuilt**. Anything a block entity stored about *other* blocks (a position, a ship UUID) points at the old location afterwards unless a **fixer** rewrites it. If your addon has block entities that reference other blocks and might be built on a ship, you need fixers.

## How a move works

`space.SubLevelWarper.warpSubLevel(ServerSubLevel, Level)`:

1. Collects the ship and every ship Sable says is connected to it (`SubLevelHelper.getConnectedChain`: ropes, springs, swivel bearings, docked ships).
2. Notes every entity standing on or riding any of them.
3. **Disassembles contraptions** on the ships.
4. Saves each ship's whole plot to NBT with `SubLevelTemplate.save` — block states, block entities, light, scheduled ticks, heightmaps — independent of dimension.
5. Creates new ships in the target dimension and loads the plots with `SubLevelTemplate.load`, which runs **every block entity's NBT through `BlockEntityRegistry.modifyNBT`** before restoring it, then explicitly registers every block with Sable's physics, collision and mass systems.
6. Moves the entities and removes the old ships.

Because each ship gets a new UUID and a new plot location, two things change: **ship UUIDs** and **block positions** (offset by how far the plot moved).

## Registering a fixer

Register in common setup. The key is your block entity **type ID** (the `"id"` field in its saved NBT):

```java
import com.createastronautics.space.fixer.BlockEntityRegistry;

@SubscribeEvent
static void commonSetup(FMLCommonSetupEvent event) {
    event.enqueueWork(() -> {
        // BlockPos stored as an int array under "Target" and "Source"
        BlockEntityRegistry.publishPosFixer("youraddon", "laser_relay", Set.of("Target", "Source"));

        // Same tags on several block entity types
        BlockEntityRegistry.publishCompoundPosFixer("youraddon", Set.of("pipe_a", "pipe_b"), Set.of("Controller"));

        // A ship UUID under "ShipId"
        BlockEntityRegistry.publishUUIDFixer("youraddon", "tether", Set.of("ShipId"));

        // A UUID of another ship plus a position on that ship
        BlockEntityRegistry.publishConnectionFixer("youraddon", "dock_clamp", "OtherShip", "OtherPos");

        // Anything else
        BlockEntityRegistry.publishCustomFixer("youraddon", "weird_machine", new MyFixer());
    });
}
```

| Method | Rewrites |
|---|---|
| `publishPosFixer(ns, be, tags)` | Top-level **int-array** `BlockPos` tags (`NbtUtils.writeBlockPos` format), offset by the ship's move |
| `publishCompoundPosFixer(ns, bes, tags)` | Same, for several block entity types |
| `publishUUIDFixer(ns, be, tags)` | Ship UUID tags, old → new |
| `publishCompoundUUIDFixer(ns, bes, tags)` | Same, for several types |
| `publishConnectionFixer(ns, be, subLevelTag, positionTag)` | A UUID of another (connected) ship, and a position on *that* ship |
| `publishCustomFixer(ns, be, accessor)` | Whatever your `BlockEntityAccessor` does |

Several fixers can be registered for one type; they run in order.

## Writing a custom fixer

Extend `space.fixer.BlockEntityAccessor` and change `info.tag()` in place:

```java
public class MyFixer extends BlockEntityAccessor {
    @Override
    public CompoundTag modifyNBT(BlockEntityRegistry.BlockEntityInfo info) {
        CompoundTag tag = info.tag();
        // How far this block's own ship moved:
        Vec3i offset = info.moveInfo().oldToNewSubLevelMap().get(info.oldSubLevelID()).second();
        if (tag.contains("Links", Tag.TAG_LIST)) {
            ListTag links = tag.getList("Links", Tag.TAG_COMPOUND);
            for (int i = 0; i < links.size(); i++) {
                CompoundTag l = links.getCompound(i);
                l.putInt("X", l.getInt("X") + offset.getX());
                l.putInt("Y", l.getInt("Y") + offset.getY());
                l.putInt("Z", l.getInt("Z") + offset.getZ());
            }
        }
        return tag;
    }
}
```

`BlockEntityInfo` is `(CompoundTag tag, UUID oldSubLevelID, MoveInfo moveInfo)`. `MoveInfo` is `(HashMap<UUID, Pair<UUID, Vec3i>> oldToNewSubLevelMap, Vector3d translationOffset, ServerLevel oldDimension, ServerLevel newDimension)`. Each map entry takes an old ship UUID to its new UUID (`first()`) and the block offset of its plot (`second()`). `Pair` is `com.createastronautics.space.Pair`.

## Built-in fixers

The mod registers fixers for Create, Create Aeronautics and Simulated (`space.ShipMoveFixers`), including: kinetic `Source` pointers on dozens of Create block entities; belts; vaults and fluid tanks (`Controller`, `LastKnownPos`); display links; drills and saws; rope and elevator pulleys; mechanical, windmill and clockwork bearings; mechanical pistons; propeller bearings; Simulated springs, rope connectors and winches, docking connectors and swivel bearings. Other mods' block entities pass through unchanged.

## Tips

- If your positions are stored **relative** to the block entity, you don't need a fixer.
- `PosBlockEntityAccessor` logs at INFO level whenever a tag it was told to fix is missing — handy for checking your tag names.
- Test with `/astronautics_move_ship <dimension>` while standing on a ship.
- Cross-dimension ship transfer is ported from Create-Cosmonautics' "Dimensional Sable" module; see [[credits-and-licensing]].
