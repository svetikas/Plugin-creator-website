# Fun basics

Fun is TheoTown's built-in way to make buildings and roads react to their environment and to the player. This page explains the condition/action model behind it and walks through a few examples. It adapts the "Fun basics" and "Functionality using fun" threads by Lobby, together with clarifications from the community.

## The condition/action model

A fun array is an array of objects we refer to as *transitions*, because they are similar to the transitions in a state machine. A transition has the (simplified) form:

```text
if (condition) then do actions
```

As JSON, a transition is an object with a `condition` and an `actions` list:

```json
"fun": [
  {
    "condition": {"type": "building", "frame": 0},
    "actions": [
      {"type": "frame", "frame": 1}
    ]
  }
]
```

- The `condition` is an object that is evaluated to true or false. If this tag isn't defined, the transition acts as if there were a condition that is always true.
- The `actions` are action objects that may be executed if the condition is true.
- The ability to provide multiple transitions allows us to perform different actions on different conditions.

The [conditions and actions reference](conditions-and-actions.md) lists all conditions and actions the game understands.

## When fun is evaluated

Different attributes decide when the fun is evaluated:

- `"fun"` — evaluated for each building/road that's placed on the map, on a daily basis.
- `"on click fun"` — evaluated when the user taps a building or road.
- `"random fun"` — evaluated daily, regardless of whether there are real instances of this building/road. The context (x, y) is chosen randomly, which might be useful to spawn stuff from nowhere.
- `"on built fun"` — happens when the build time of the building finishes.

You can define `"fun"` and `"on click fun"` both in a single plugin, so you can do daily transitions as well as touch sensitive transitions.

## Worked example: switching frames

To keep things simple, we use frames which are built into the game. The starting point is a simple 1x1 decoration:

```json
[
  {
    "id": "$deco_fun_sample00",
    "type": "decoration",
    "width": 1,
    "height": 1,
    "frames": [{"x": 288, "y": 0, "w": 32, "h": 32, "count": 2, "offset x": 1024, "offset y": 1024}]
  }
]
```

The frames definition loads two frames of this image:

![](../../assets/guides/fun/fun-basics/graphics.png){: .img-crisp .img-checkered .img-full}

Now let's add some fun to it:

```json
[
  {
    "id": "$deco_fun_sample00",
    "type": "decoration",
    "width": 1,
    "height": 1,
    "frames": [{"x": 288, "y": 0, "w": 32, "h": 32, "count": 2, "offset x": 1024, "offset y": 1024}],
    "fun": [
      {
        "condition": {"type": "building", "frame": 0},
        "actions": [
          {"type": "frame", "frame": 1}
        ]
      }
    ]
  }
]
```

What does this code do? If the building was placed with frame 0, it will eventually switch to frame 1. The condition checks whether there's a building at the current position (that is, the position of the building in which we define fun) which has frame 0 as current frame. If this is true, the action sets the frame of the building at the current position to 1.

It's boring if our plugin just switches frame 0 to 1, so we add a second transition to switch back:

```json
"fun": [
  {
    "condition": {"type": "building", "frame": 0},
    "actions": [
      {"type": "frame", "frame": 1}
    ]
  },
  {
    "condition": {"type": "building", "frame": 1},
    "actions": [
      {"type": "frame", "frame": 0}
    ]
  }
]
```

You might ask: after the first transition set the frame to 1, the condition of the second transition becomes true, so the frame will be set back to 0 immediately? Not quite — all conditions of all transitions are evaluated at the same time, and afterwards only **one** transition whose condition was true is selected to perform its actions. For `"fun"` this process is performed daily, so the building will switch its frame each day, except you pause the game.

## Tap sensitivity

You might say that the same behavior can be achieved with an animation, and that's true — for this particular functionality an animation would be the easier choice. But what if we want the building to change its frame only when the user taps on it? We cannot achieve this with animations alone, but with fun it's fairly easy: we just replace `"fun"` with `"on click fun"`:

```json
[
  {
    "id": "$deco_fun_sample00",
    "type": "decoration",
    "width": 1,
    "height": 1,
    "frames": [{"x": 288, "y": 0, "w": 32, "h": 32, "count": 2, "offset x": 1024, "offset y": 1024}],
    "on click fun": [
      {
        "condition": {"type": "building", "frame": 0},
        "actions": [
          {"type": "frame", "frame": 1}
        ]
      },
      {
        "condition": {"type": "building", "frame": 1},
        "actions": [
          {"type": "frame", "frame": 0}
        ]
      }
    ]
  }
]
```

This fun will now be performed only if the user taps on the building.

## Execution behavior with multiple transitions

If there is only one transition, execution is trivial: if the condition is true, the action list is executed with probability `p`. With multiple transitions things get a bit more complicated:

- Only one action list can be executed at a time. If multiple transitions have a condition that is true, the game selects one of them randomly (using the probability `p` of each transition) and executes its action list.
- The sum of all probabilities determines if an action list will be executed at all. If the sum is >= 1, an action list will be executed in any case.
- `"p"` is a floating point number from 0 to 1, the probability to actually execute the actions if the condition is true. It is 1 by default.

Two more transition attributes smooth out the randomness:

- `"always": true` — a transition with this attribute will always be executed once its condition is true, instead of being selected randomly. Use it if you have multiple transitions and don't want any randomness in execution.
- `"double check": true` — for performance reasons, condition evaluation is decoupled from action execution by default. The issue is that the actions of a plugin may violate the condition of another transition, which would then be executed although its condition isn't true anymore. `"double check": true` makes the game check the condition a second time right before action execution. An example where you need this are animals: you don't want them to vanish by running into each other.

Within an action object, `"ignore": true` tells the game not to abort the execution of the action list if this particular action fails (for example if you try to build a regular building on water).

## Coordinates and neighbors

Conditions can be checked relative to the building that defines the fun. Use `x` and `y` to look relative to the current building's position:

```json
"condition": {"type": "building", "id": "$otherbuildingid", "x": 1, "y": 0, "frame": 7}
```

`"x": 1, "y": 0` is the neighboring tile in south-east direction (if the city is not rotated). The `x` and `y` attributes move the context and aren't specifically connected to the check itself.

For buildings larger than 1x1, the coordinates still start at 0 within the building's footprint, as illustrated for a 2x2 building:

![](../../assets/guides/fun/fun-basics/coordinates.png)

To check a whole area, the `count` condition evaluates all inner conditions and counts how many of them hold true. The count condition is then true iff `min <= n <= max` or `n = z`, depending on whether you provided `min`, `max` or `z`. Say you want a building to spread only if no other building of the given id lies within four tiles in each direction:

![](../../assets/guides/fun/fun-basics/4tiles.png)

```json
"condition": {
  "type": "count",
  "z": 0,
  "inner": [
    {"type": "building", "id": "$building2", "x": 1},
    {"type": "building", "id": "$building2", "x": 2},
    {"type": "building", "id": "$building2", "x": 3},
    {"type": "building", "id": "$building2", "x": 4},
    {"type": "building", "id": "$building2", "y": 1},
    {"type": "building", "id": "$building2", "y": 2},
    {"type": "building", "id": "$building2", "y": 3},
    {"type": "building", "id": "$building2", "y": 4},
    {"type": "building", "id": "$building2", "x": -1},
    {"type": "building", "id": "$building2", "x": -2},
    {"type": "building", "id": "$building2", "x": -3},
    {"type": "building", "id": "$building2", "x": -4},
    {"type": "building", "id": "$building2", "y": -1},
    {"type": "building", "id": "$building2", "y": -2},
    {"type": "building", "id": "$building2", "y": -3},
    {"type": "building", "id": "$building2", "y": -4}
  ]
}
```

This code isn't short by any means, but at least it works. The more general `nearby` condition applies a single inner condition on all 8 neighboring tiles and checks the number of fulfilled ones against `min` and `max`, which is a shorter way to express "how many neighbors".

## Next steps

- [Conditions and actions](conditions-and-actions.md) — the full reference of conditions and actions.
- [Variables](variables.md) — store state so buildings can coordinate with each other.
- [Detect firework wires using Fun](detect-firework-wires-with-fun.md) — react to firework wires with a single condition.

<sub>
This page has been adapted from topics
[1](https://forum.theotown.com/viewtopic.php?t=5016) and
[2](https://forum.theotown.com/viewtopic.php?t=4301)
on the official TheoTown forum.
</sub>