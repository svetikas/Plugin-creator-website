# City background

TheoTown draws the background as a tile frame that is drawn over and over again,
so you can replace it with your own graphics. There are, however, some special
cases due to elevated coastlines.

![](../assets/guides/override-background/preview.png){: style="width:100%;"}

## The required frames

To override the background you have to provide 3 frames:

![](../assets/guides/override-background/explain.png){: .img-crisp .img-checkered style="width:100%;"}

Frames b and c are used to draw the background above water at the edges. This is
crucial, because ocean is drawn everywhere and has to be overdrawn at the correct
positions.

!!! info "Added in version 1.11.08"
    Starting with game version 1.11.08 you should also provide a fourth frame
    that will be used for more optimized drawing:

    ![](../assets/guides/override-background/optimized.png){: .img-crisp .img-checkered style="width:50%;"}

    It should represent a 4x4 tile grid of frame a. Providing it reduces draw
    calls significantly if a lot of background is visible on the screen.

## Example

The code to override the background looks like this:

```json
[
  {
    "override": true,  // Required when replacing an existing draft
    "id": "$anim_blank00",
    "type": "animation",
    "frames": [
      // Frame a: the base tile
      {"bmp": "frames.png", "w": 32, "h": 16, "handle y": 8},
      // Frame b: background above water at the edge
      {"bmp": "frames.png", "x": 32, "w": 16, "h": 16, "handle y": 8},
      // Frame c
      {"bmp": "frames.png", "x": 48, "w": 16, "h": 16, "handle x": -16, "handle y": 8},
      // Frame d (since 1.11.08): 4x4 tiled grid of frame a
      {"bmp": "frames_tiled.png", "handle y": 32}
    ]
  }
]
```

Because you are responsible for setting the frame handles properly, it is recommended to reuse the code instead of writing it on your own.
Note that the example replaces the `$anim_blank00` animation draft, so it needs
the `"override": true` flag — see [Explicit plugin overriding](explicit-plugin-overriding.md).

## Sample graphics

The original frames look like this:

![](../assets/guides/override-background/original.png){: .img-crisp .img-checkered .img-full}

The example from the original forum topic replaces the background with a black one:

![](../assets/guides/override-background/new-1.png){: .img-crisp .img-checkered .img-full}
![](../assets/guides/override-background/new-2.png){: .img-crisp .img-checkered style="width:50%;"}

For your own background, just recolor these images. The complete sample plugin
from the topic:

[:material-file-download: own_background.zip](../assets/guides/override-background/own_background.zip)

<sub>
This page has been adapted from
[a topic](https://forum.theotown.com/viewtopic.php?t=5191)
on the official TheoTown forum.
</sub>
