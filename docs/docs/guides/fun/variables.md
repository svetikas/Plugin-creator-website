# Variables

Wouldn't it be useful to have some sort of state you can access from all of your plugins? That's what variables are for. They are stored globally for the whole city and can be accessed by any plugin. For now, variables can only hold integers. To access a variable you have to give it a name like `$vars_switch_myvar`. A great thing about variables is that they can be accessed from anywhere. Also, variables will be saved if the player leaves a city.

Alongside regular variables, the game exposes *virtual variables* that it manages internally — see [Virtual variables](#virtual_variables) below.

## Setting a variable

Setting a variable is an action of type `set`. The name of the variable is provided as `id`, the value you want to assign can be provided with the `code` tag, which allows similar code as the `value` condition:

```json
"actions": [
  {"type": "set", "id": "$vars_switch_myvar", "code": "1-$vars_switch_myvar"}
]
```

This code updates the value of the variable `$vars_switch_myvar` to `1 - $vars_switch_myvar`. Calling this assignment multiple times leads to a value sequence of 0, 1, 0, 1, 0, 1, ... (the value of unassigned variables is 0). To just increment a counter, write:

```json
"actions": [
  {"type": "set", "id": "$other_var", "code": "1+$other_var"}  // $other_var := 1 + $other_var
]
```

## Reading a variable

Variables can be read with a condition of type `value`. In the `code` string you can provide a simple expression that may contain variable names:

```json
"condition": {  // This condition is only true if $vars_switch_myvar == 1
  "type": "value",
  "code": "$vars_switch_myvar",
  "z": 1
}
```

## Expressions in code

The `code` tag supports a bunch of integer operations:

```text
a+b  // Sum of a and b
a-b  // Subtracts b from a
a*b  // Multiplies a by b
a/b  // Divides a by b
a%b  // Modulus operator on a and b
a^b  // Binary XOR operation on a and b
```

Two special variables are accessible in code: `x` and `y`, which contain the x and y value of the current context. You can combine operations, but they are always executed from left to right (like a simple calculator). Here is a condition that is only true for tiles that lie on a checkerboard-like pattern:

```json
{"type": "value", "code": "x+y%2", "z": 0}  // (x+y)%2 can only be 0 or 1
```

Comparisons are supported as well. The supported comparison operators are `<=`, `>=`, `==`, `<` and `>`, so you can write expressions like `x>0` or `y/2<=x+1`.

## Variable naming

You are pretty free in how you name your variables, but we recommend that the name always starts with `$` (variables without `$` are supposed to be [virtual](#virtual_variables)) and that it contains name identifiers for you or your plugin, to make name collisions with other plugins more unlikely.

## Virtual variables

Virtual variables are variables that are used by the game internally and are exposed for use in fun. Unlike user defined variables, virtual variables don't have to be readable and writable at the same time. It's not defined what happens if you try to read a non-readable virtual variable; if you try to set a non-writeable virtual variable, nothing will happen. All variables written in CAPITAL LETTERS are constants and read-only; everything else is writable.

| Variable | Values | Description |
|---|---|---|
| `roadAutoJoin` | 0 or 1 | Determines whether placed road connects automatically to neighboring roads (game wide). You should set it back to its original value after using it. |
| `winter` | 0, 1 or 2 | Can be used to control winter (game wide): 0 = auto, 1 = on, 2 = off. |
| `weatherTime` | integer | Can be used to control weather. See the [Weather manipulation](https://forum.theotown.com/viewtopic.php?t=5903) topic for more information. |
| `weatherFog` | 0 or 1 | Can be used to enable (1) or disable (0) fog. |
| `weatherLocked` | 0 or 1 | Can be used to lock (1) or unlock (0) the weather timer. |
| `WEATHER_NORMAL` | constant 0 | New cities will start with this weather time. |
| `WEATHER_SUNNY` | constant 290373 | This weather time will lead to sunny weather. |
| `WEATHER_RAIN` | constant 849711 | This weather time will lead to rainy weather. |
| `WEATHER_LIGHTNING` | constant 622697 | This weather time will lead to lightning. |
| `day` | integer | Absolute day of the current date. |
| `cityRotation` | 0, 1, 2, 3 | Rotation of the city. Default rotation is 0; higher numbers mean 90 degree clock-wise rotation of the map. |
| `buildingCount` | integer, read-only | Number of buildings in the city. |
| `roadCount` | integer, read-only | Number of roads in the city. |
| `wireCount` | integer, read-only | Number of wires in the city. |
| `pipeCount` | integer, read-only | Number of pipes in the city. |
| `disaster` | 0 or 1 | Is 1 if a disaster is currently active. |
| `music` | 0 or 1 | Current setting for background music (on = 1, off = 0). |
| `demand_XY` | integer, read-only | Demand for res/com/ind for a specific level. X: `res`, `com`, `ind`; Y: 0, 1, 2. For example, to read the demand for level II commercial you would use `demand_com1`. `demand_XY` contains the offset that is given by `demand_XY_offset`. |
| `demand_XY_offset` | integer | Modifyable offset for demand. For XY see the explanation of `demand_XY`. |
| `gameSpeed` | 0–4 | Sets the speed in your city: 0 pause, 1 slow, 2 normal, 3 fast, 4 ultra fast. Added in version 471. |
| `gameMode` | 0–4 | Numerical representation of the current game mode: 0 sandbox, 1 easy, 2 medium, 3 hard, 4 free. |

Example — turn background music off:

```json
"actions": [{"type": "set", "id": "music", "code": "0"}]
```

In recent versions you can write the following instead, which means exactly the same thing:

```json
"actions": ["music=0"]
```

## Worked example: a switch and a light

Suppose you want a switch that can be switched by the user — ![](../../assets/guides/fun/variables/switch.png){: style="image-rendering:crisp-edges;"} — together with indicator lights that show the current state of the switch — ![](../../assets/guides/fun/variables/light.png){: style="image-rendering:crisp-edges;}.

The code for that looks like this:

```json
[
  {
    "id": "$vars_switch00",
    "type": "decoration",
    "width": 1,
    "height": 1,
    "frames": [{"bmp": "switch.png", "w": 32, "h": 16, "count": 2}],
    "selectable frames": false,
    "random frame": false,
    "on click fun": [
      {
        "actions": [
          {"type": "set", "id": "$vars_switch_myvar", "code": "1-$vars_switch_myvar"},  // Switch state of variable between 0 and 1
          {"type": "frame", "code": "$vars_switch_myvar"}  // Set frame accordingly
        ]
      }
    ],
    "fun": [
      {
        "actions": [{"type": "frame", "code": "$vars_switch_myvar"}]  // Update frame on a daily basis (necessary if multiple switches exist)
      }
    ]
  },
  {
    "id": "$vars_light00",
    "type": "decoration",
    "width": 1,
    "height": 1,
    "frames": [{"bmp": "light.png", "w": 32, "h": 16, "count": 2}],
    "selectable frames": false,
    "random frame": false,
    "fun": [
      {
        "actions": [{"type": "frame", "code": "$vars_switch_myvar"}]  // Update frame
      }
    ]
  }
]
```

The switch toggles the global variable between 0 and 1 and sets its own frame accordingly. The light buildings read the same variable daily and update their frame, so all indicators show the state of the switch.

## Limitations

- Variables are city-wide, so you cannot have a per-building value with them. If you need storage that belongs to a single building, use the Lua function [Tile.getBuildingStorage](https://doc.theotown.com/modules/Tile.html#getBuildingStorage) instead.

For how variables are read and written in transitions, see [Fun basics](fun-basics.md); the full list of conditions and actions is in [Conditions and actions](conditions-and-actions.md).

<sub>
This page has been adapted from topics
[1](https://forum.theotown.com/viewtopic.php?t=5736) and
[2](https://forum.theotown.com/viewtopic.php?t=5959)
on the official TheoTown forum.
</sub>