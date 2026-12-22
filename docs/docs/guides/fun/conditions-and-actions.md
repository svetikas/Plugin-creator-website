# Conditions and actions

This page is a reference of the conditions and actions that the fun system understands.

A generic condition looks like:

```json
"condition": {"type": "condition name"}
```

and a generic action list looks like:

```json
"actions": [{"type": "action name"}]
```

Possible additional attributes for conditions are: `id`, `x`, `y`, `z`, `min`, `max`, `frame`, `level`, `inner`, `invert`, `code`.

Possible additional attributes for actions are: `id`, `x`, `y`, `z`, `x2`, `y2`, `frame`, `invert`, `ignore`, `level`, `inner`.

How conditions and actions are combined into transitions, and how transitions are executed, is described in [Fun basics](fun-basics.md).

## Conditions

| Condition | Description |
|---|---|
| `building` | Checks for a building. If `id` and/or `frame` is provided, they will be checked on that building. The result is true iff there's a building that meets the given id/frame. |
| `buildable` | Checks if the building given by ID is buildable by user at given x/y. |
| `building nearby` | Counts how many buildings of the specified id are on one of the 8 neighboring tiles. It then checks whether this number is >= `min` and <= `max`. |
| `wire` | Is true if a wire with given ID is built at given x/y. If the ID is not defined, the game checks for any building with wire type. |
| `road` | Is true if there's road at the current position. If you provide an `id`, it checks whether the road there also has this specific id. If you provide `level`, it checks whether there's road at that specific level (0 = ground, 1 = air). `x` and `y` move the context. |
| `road decoration` | Checks whether there's a road decoration (if provided: of the given id) at x, y. |
| `road occupation` | Reserved for future use. |
| `fence` | Checks whether there's a fence on the given tile. If `frame` is provided it will be interpreted as edge index to check. |
| `pipe` | Checks whether there's a pipe (if provided: of the given id) at x, y. |
| `tree` | Checks whether there's a tree (if provided: of the given id) at x, y. |
| `and` | Is only true if all inner conditions are true (or if there are no inner conditions). |
| `or` | Is true if at least one inner condition is true. |
| `true` | Is always true. If you don't provide any condition, this one is the default. |
| `false` | Is always false. |
| `count` | Counts the number of true inner conditions. The number is then checked against `min + z <= x <= max + z`. |
| `nearby` | Applies the inner condition (only one) on all 8 neighboring tiles. The number of fulfilled ones is then checked against `min + z <= x <= max + z`. |
| `frame` | Checks whether the frame of the building at x, y fulfills `min + z <= frame <= max + z`. Also works for roads, but then checks the alignment (0 <= alignment <= 15) rather than the frame. Specify `"code": "f"` to check for the actual frame (to detect one-way directions). |
| `land` | Checks whether the tile at x, y is land (if specified: of the given id). |
| `water` | Checks whether the tile at x, y is water (if specified: of the given id). |
| `road usage` | Evaluates the road usage at the current position and checks whether it's in the provided range. It returns the average usage of a road in percent, with values from 0 to 100; it goes above 0 if there's a car. |
| `zone` | Checks whether the zone — given by `id` — is set at the current position. |
| `building count` | Counts how often the building — given by `id` — is built in the current city. |
| `value` | Checks whether the value of an evaluated code is in a certain range. The string provided in `code` is evaluated to a value; the condition is true iff `min + z <= code <= max + z` is fulfilled. Default values for `min`, `max` and `z` are 0, so you usually only provide `min` and `max`, or `z`. |
| `burning` | Returns true if the building at the current position is burning. |
| `upgrade` | Checks whether the upgrade — given by `id` — is applied to the building at the current position. |
| `date` | Is true if the current game day is the given number. Possible values for `z` are 0–359; `min` and `max` can be used to specify a range. |
| `sandbox` | Is true if the current city is in sandbox mode. |
| `ground` | Checks whether there's ground of the given id at the current position. |
| `map size` | The original thread did not provide a description for this condition. |
| `rect` | Checks if the inner condition occurs >= `min` and <= `max` times within a rectangle of width `w` and height `h`. |
| `animation running` | True if the animation of the building's animation slot specified by attribute `level` is running, false otherwise. |
| `performance` | Evaluates the performance of the building at position x, y and checks it against `= z` or `>= min` and `<= max`. Values range from 0 to 100. |
| `rnd` | Generates a random integer `x` between 0 and `frame` exclusively (namely 0, 1, ..., `frame` - 1). The condition is true iff `min <= x <= max`. |
| `rank` | True once the user has reached a rank within the given `min`/`max` range. Ranks start with index 0. Added in version 1.8.84. |

Examples:

```json
// Only fulfilled if the date is within the first year
"condition": {"type": "value", "code": "day/360"}
```

```json
// True in default rotation only (cityRotation values are 0-3)
"condition": {"type": "value", "code": "cityRotation", "z": 0}
```

```json
// Random number in [0,9], checked to be within 0-3
"condition": {"type": "rnd", "min": 0, "max": 3, "frame": 10}
```

```json
// True once the user has reached rank index 3
"condition": {"type": "rank", "min": 3, "max": 9999}
```

The `value` condition is the gateway to [variables](variables.md), both regular and virtual ones.

## Actions

| Action | Description |
|---|---|
| `build` | Builds whatever is given as `id`. If provided, the given `frame` will be used. For roads, `z` can be used to provide the level to build at (0 or 1). For fences, if `frame` is provided (0–3) it is interpreted as edge index where to place the fence; if no frame was provided, the fence is built around the context area. |
| `remove` | Removes anything from the given position. Convenient to ensure that a building can be built. |
| `remove fence` | Removes the fence at the current location. If `frame` is provided it will be interpreted as edge index to remove. |
| `remove pipe` | Removes the pipe at the given position. If `id` is provided, the pipe will only be removed if it matches that id. |
| `remove road decoration` | Removes the road decoration at the given position and level. If `id` is provided, only road decorations with matching id will be removed. |
| `remove road occupation` | Removes the road occupation at the given position and level. Reserved for future use. |
| `frame` | Sets the frame of the building at x, y to the specified frame. The frame can also be specified using `code`. |
| `burn` | Initiates a fire on the building at x, y. Be aware that not all buildings can burn. |
| `extinguish` | Extinguishes the fire of the building at x, y. |
| `play` | Plays the sound from the given `id`. |
| `notify` | Shows a notification to the player. See the [Notifications](https://forum.theotown.com/viewtopic.php?t=4730) topic for details. |
| `disaster` | Issues a disaster at the given position. The disaster is specified using the `id` tag; see the list below. Set `"frame": 0` to let the disaster spawn at a random position. If the disaster wasn't issued successfully, further actions won't be executed; set `"ignore": true` to change this behavior. |
| `toast` | Shows an Android toast overlay with `id` as content. Especially useful for debugging. |
| `firework` | Emits the firework specified by `id` at x, y. |
| `set` | Sets the value of the variable `id` to the value given in `code`. See [Variables](variables.md). |
| `performance` | Applies the performance provided in `code` to the building at x, y (values 0–100). |
| `animation pause` | Pauses the animation slot `level` (0 by default). Additionally sets the frame to `frame` if specified. |
| `animation resume` | Resumes the animation slot `level` (0 by default). Additionally sets the frame to `frame` if specified. |
| `rect` | Executes the inner actions for each of the specified tiles of a rectangular area. See the example below. |
| `call` | Can be used to call a Lua function. See the [Call Lua from Fun](https://forum.theotown.com/viewtopic.php?t=10561) topic. |

### Disaster ids

The `disaster` action accepts the following values for `id`:

- `fire`
- `meteor`
- `earthquake`
- `nuke`
- `tornado`
- `nuclear plant`
- `illness`
- `flooding`
- `riot`
- `crime`
- `ufo`
- `generic building`

Examples:

```json
// Trigger a nuke when the building is tapped
"on click fun": [
  {
    "actions": [{"type": "disaster", "id": "nuke"}]
  }
]
```

```json
// Show a toast; the content of ${*} is evaluated at runtime,
// so variables can be printed
"actions": [{"type": "toast", "id": "The value of the variable is ${$myvar}"}]
```

### Rect actions

The `rect` action executes its inner actions for each tile of the given rectangle (described by `w`, `h` and `inner`), introduced in version 473 by CommanderABab:

```json
// Removing a 4x4 tile area and zoning it dense industrial
"actions": [
  {
    "type": "rect",
    "w": 4,
    "h": 4,
    "inner": [
      {"type": "remove"},
      {"type": "build", "id": "$zoneindustrial_lvl2"}
    ]
  }
]
```

## Notes

- By default, execution of an action list is aborted once an action fails. Add `"ignore": true` to an action object to keep going if this action fails.
- `"on built fun"` should not be used to duplicate the same building within the plugin, as you will likely run into a stack overflow.
- Conditions and actions can be combined arbitrarily with `and`/`or` groups and `count`/`nearby`/`rect` to check areas; see [Fun basics](fun-basics.md) for worked examples.

<sub>
This page has been adapted from topics
[1](https://forum.theotown.com/viewtopic.php?t=4532),
[2](https://forum.theotown.com/viewtopic.php?t=5961) and
[3](https://forum.theotown.com/viewtopic.php?t=8202)
on the official TheoTown forum.
</sub>