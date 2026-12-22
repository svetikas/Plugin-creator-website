# Wires and pipes

The `wire` and `pipe` draft types let you define your own variants of the power
lines and water pipes in the game. This tutorial, by NotPFA, shows the basic
definitions.

## Wires

```json
[
  {
    "id": "$custom_wire00",
    "type": "wire",
    "width": 1,
    "height": 1,
    "frames": [
      {"bmp": "wire.png", "w": 32, "h": 32, "count": 16},
      {"bmp": "wire.png", "y": 32, "w": 32, "h": 32, "count": 16}
    ],
    "spacing": 3,
    "max spacing": 8,
    "price": 30,
    "monthly price": 0,
    "connectable": false,
    "level": 0,
    "power": -0.1,
    "water": 0,
    "energy radius": 5,
    "super conductive": false
  }
]
```

The frames are taken from a sprite sheet that contains two rows of 16 frames
each:

![](../assets/guides/wires-and-pipes/wires.png){: style="width:100%; background-color:black;"}

Besides `spacing` and `max spacing`, the wire draft also exposes attributes
such as `power`, `water`, `energy radius` and `super conductive`.

## Pipes

The pipe definition looks like this:

```json
[
  {
    "id": "$custom_pipe00",
    "type": "pipe",
    "frames": [{"bmp": "pipe.png", "w": 32, "count": 16}],
    "price": 50,
    "water radius": 4
  }
]
```

![](../assets/guides/wires-and-pipes/pipes.png){: style="width:100%; background-color:black;"}

<sub>
This page has been adapted from
[a topic](https://forum.theotown.com/viewtopic.php?t=17573)
on the official TheoTown forum.
</sub>