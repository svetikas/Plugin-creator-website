# Fences

TheoTown has a dedicated `fence` draft type that lets you define fences for your
own plugins. A fence is described by its frames, its price and, optionally, an
animation.

Here is a complete example, as documented by 1Code:

```json
[
  {
    "id": "$fence_real00",
    "type": "fence",
    "frames": [
      // The flat frames of the fence
      {"x": 40, "y": 352, "w": 16, "h": 16, "count": 2, "handle y": 8},
      // The slope frames, referenced via offsets
      {"x": 884, "y": 334, "w": 17, "h": 24, "handle y": 16, "offset x": 2048, "offset y": 1024},
      {"x": 901, "y": 334, "w": 18, "h": 24, "handle y": 16, "offset x": 2048, "offset y": 1024},
      {"x": 919, "y": 334, "w": 18, "h": 24, "handle y": 16, "offset x": 2048, "offset y": 1024},
      {"x": 937, "y": 334, "w": 17, "h": 24, "handle y": 16, "offset x": 2048, "offset y": 1024}
    ],
    "price": 100,
    // Fences also support animation
    "animation": [{"id": "$any_animation_id_you_choose00"}]
  }
]
```

The example takes its frames from a larger sprite sheet, so every frame entry
specifies a position (`x`, `y`) within the image.

## Frames

The first frame entry defines the flat frames of the fence:

![](../assets/guides/fences/flat.png){: .img-checkered .img-crisp .img-full }

The remaining entries define the slope frames:

![](../assets/guides/fences/slope.png){: .img-checkered .img-crisp .img-full }

## Animation

Fences also support animations. The `animation` attribute takes a list of
[animations](animations.md) that are referenced by their IDs:

```json
"animation": [{"id": "$any_animation_id_you_choose00"}]
```

<sub>
This page has been adapted from
[a topic](https://forum.theotown.com/viewtopic.php?t=13521)
on the official TheoTown forum.
</sub>