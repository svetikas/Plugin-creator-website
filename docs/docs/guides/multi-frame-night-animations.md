# Multi-frame night animations

The [lights and night animations guide](lights-and-night-animations.md) covers the simple case: one building with one rotation and one night animation.
This guide covers the more advanced cases, where different frames — for example different rotations, levels or states — each need their own night animation:

- [Different frames with different night animations](#different_frames_with_different_night_animations)
- [Rotatable animations](#rotatable_animations)
- [Night animations for diagonal vehicles](#night_animations_for_diagonal_vehicles)

It is a good idea to be familiar with [animations](animations.md) and with [Aligning frames](frame-alignment.md) before reading on.

## Different frames with different night animations

If your building has several frames and each frame should light up differently at night, you define one animation draft per night animation and then link each draft to a specific building frame with `"frame"`.

Here is a complete example from **Galliano.M** (the screenshot below annotates the parts of the JSON with colored boxes):

![](../assets/guides/multi-frame-night-animations/annotated-json.png)

```json
[
  {
    "id": "$Night_Animation2022A",
    "type": "animation",
    "light": true,
    "light switching": true,
    "frames": [
      {
        "bmp": "your_night_anim(01).png",
        "handle y": 30,
        "handle x": -6
      }
    ]
  },
  {
    "id": "$Night_Animation2022B",
    "type": "animation",
    "light": true,
    "light switching": true,
    "frames": [
      {
        "bmp": "your_night_anim(02).png",
        "handle y": 30,
        "handle x": -6
      }
    ]
  },
  {
    "id": "$sample.plugin.unique.id.res00",
    "type": "residential",
    "author": "Lobby & theotheoderich",
    "width": 3,
    "height": 3,
    "draw ground": true,
    "animation": [
      {"id": "$Night_Animation2022A", "x": 0, "y": 0, "frame": 0},
      {"id": "$Night_Animation2022B", "x": 0, "y": 0, "frame": 1}
    ],
    "frames": [
      {"bmp": "sample_bmp(01).png"},
      {"bmp": "sample_bmp(02).png"}
    ],
    "level": 3
  }
]
```

How the pieces fit together:

- The first two drafts (the green and orange boxes in the screenshot) are the night animations.
  The amount can be freely increased — one draft per night animation you need.
- `"handle y"` and `"handle x"` are **not fixed values**: the lights and windows of your building and your
  animation will likely not line up out of the box, so adjust these numbers until the animation sits in the
  right place. See [Aligning frames](frame-alignment.md) for a refresher on the handle attributes.
- In the `"animation"` array (the blue box) you reference the animation drafts by ID. `"frame"` specifies
  which building frame the animation is linked to: default = 0, second = 1, third = 2, etc.
- The `"frames"` array (the yellow box) stores the base frames of your building itself.

## Rotatable animations

If all rotations of your building share the same night animation, you do **not** need one draft per rotation.

The original tutorial by **dnswodn** proposed creating four separate animation drafts and selecting them per
direction with `"frame animation indices"` (the four directions in TheoTown are SE, NE, NW and SW, mapped one
by one). However, both dnswodn and **Kulche** agree in the replies that the better way — and the one used in
this guide — is a single **rotation aware** animation draft with a 4-frame sheet, confirmed by Kulche as
"much simpler this way":

```json
[
  {
    "id": "$animation",
    "type": "animation",
    "frames": [
      {
        "bmp": "image.png",
        "w": 32, // width of a single frame; the sheet holds 4 of them
        "count": 4
      }
    ],
    "rotation aware": true
  },
  {
    // …your building draft goes here…
    "animation": [
      {"id": "$animation"}
    ]
  }
]
```

The building must be rotation aware as well (four frames, `"rotation aware": true`), otherwise you will not
get the expected result — see the [rotation aware section](lights-and-night-animations.md#rotation_aware_night_animations)
of the lights guide for a complete building example.

If you need this animation to light up at night, add `"light": true` and `"light switching": true` to the
animation draft as described in the [lights guide](lights-and-night-animations.md).

The four-draft alternative is still usable when each direction needs a genuinely different animation; the
mechanism is documented under [Frame animation indices](../attribute-types/frame-animation-indices.md).

## Night animations for diagonal vehicles

Some vehicles (for example trains) have both normal and diagonal frames, and the night animation has to cover
both sheets. **Yakka Works** shows how this was done for a train pack:

```json
[
  {
    "id": "$Your_Animation_Unique_Identification_characters",
    "type": "animation",
    "light": true,
    "light switching": true,
    "frames": [
      {
        "bmp": "Normal Frames.png", // Normal frames
        "count": 4,
        "w": 20
      },
      {
        "bmp": "Diagonal frames.png", // Diagonal frames
        "count": 4,
        "w": 32
      }
    ],
    "frames per animation": 8, // Don't forget about this
    "rotation aware": true
  }
]
```

The two frame definitions each provide 4 frames — the normal sheet and the diagonal sheet — which together make
8 frames, so `"frames per animation"` is set to 8. Here are Yakka Works' actual sheets:

![](../assets/guides/multi-frame-night-animations/train-normal-frames.png){: .img-crisp .img-full}

![](../assets/guides/multi-frame-night-animations/train-diagonal-frames.png){: .img-crisp .img-full}

The sheets above are by Yakka Works; if you reuse them, give credit to the author.

## Related guides

- [Lights and night animations](lights-and-night-animations.md) — the single-rotation case, plus a tool for aligning animations.
- [Animations](animations.md) — animation drafts and arrays.
- [Aligning frames](frame-alignment.md) — `x`, `y`, `w`, `h`, `count` and the handle attributes.

<sub>
This page has been adapted from topics
[1](https://forum.theotown.com/viewtopic.php?t=16430),
[2](https://forum.theotown.com/viewtopic.php?t=25871) and
[3](https://forum.theotown.com/viewtopic.php?t=14634)
on the official TheoTown forum.
</sub>