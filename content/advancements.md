---
title: Advancements
summary: The mod's advancement tab and how each advancement is earned.
section: Gameplay
order: 5
categories: Gameplay
---

The mod adds one advancement tab, **Create Astronautics**, in `data/createastronautics/advancement/astronautics/`.

| ID | Title | Description | Earned by | Parent |
|---|---|---|---|---|
| `astronautics/root` | Create Astronautics | Reach for the stars | Automatically (`minecraft:tick`) | — |
| `astronautics/deep_space` | I Can See My House From Here | Venture out into deep space | Entering `astronautics:deep_space` | root |
| `astronautics/moon` | It's Not Cheese? | Set foot on the Moon | Entering `astronautics:moon` | deep_space |
| `astronautics/breathable_room` | Breathing Room | Seal off a room and keep it oxygenated somewhere the air won't hold still on its own | Standing in an oxygen-fan-supplied sealed room in an airless dimension | moon |

## Custom trigger

`createastronautics:oxygenated_room` fires every tick a non-creative, non-spectator player stands in a sealed, supplied room in an airless dimension. It only takes the standard `player` predicate. Datapacks and addons can use it in their own advancements:

```json
{
  "criteria": {
    "in_room": { "trigger": "createastronautics:oxygenated_room" }
  }
}
```
