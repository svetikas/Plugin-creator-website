# Aligning frames

Have you ever wondered what `x`, `y`, `w`, `h` and `count` do when you define the frames for your plugin?
This page explains these attributes, based on a tutorial by **Yakka Works**.

A full reference of frame attributes lives in the [Frame](../attribute-types/frame/index.md) documentation.

## Width and height

**w** is used to define the width of a frame in a single image file:

```json
{
  "bmp": "frames.png",
  "w": 32 // Frames will be 32 px wide
}
```

**h** is used to define the height of a frame in a single image file:

```json
{
  "bmp": "frames.png",
  "h": 32 // Frames will be 32 px high
}
```

![](../assets/guides/frame-alignment/wh-visual.png)

## Position

**x** is used to define the coordinate of a frame in an image file, on the x (horizontal) axis:

```json
{
  "bmp": "frames.png",
  "x": 32 // Frame will be shifted 32 px to the right
}
```

**y** is used to define the coordinate of a frame in an image file, on the y (vertical) axis. This axis is mirrored:

```json
{
  "bmp": "frames.png",
  "y": 32 // Frame will be shifted 32 px down
}
```

![](../assets/guides/frame-alignment/xy-visual.png)

## Alignment: handle

**handle** is commonly used before **x** or **y**, and its function is to align the frame that's displayed in the game (not the image file). It is written as `"handle x"` and `"handle y"`:

```json
{
  "bmp": "frames.png",
  "handle x": 8
}
```

If the handle x value is negative, then the frame will be shifted to the left. The handle is not inverted along the y (vertical) axis.

For vehicles, you can use **v2** to align the frame vertically:

```json
{
  "bmp": "car.png",
  "v2": [0, 1, 2, 3, 4, 5, 6, 7]
}
```

Each number in that array represents a frame of the vehicle, as explained in the [cars guide](transport-system/cars.md).

## Count

**count** is commonly used when there are several frames in a single image file. Defining **w** is required for this to work:

```json
{
  "bmp": "frames.png",
  "w": 32,
  "count": 4 // The image file holds 4 frames side by side
}
```

This is how rotation-aware sheets are defined: instead of four frame objects, one image with `"count": 4` provides all four frames.

## Copies

**copies** is commonly used to copy the same file without repeating the same JSON object just to define the same frames. For example, copying the same frames for a one-way road:

```json
{
  "bmp": "road.png",
  "copies": 3
}
```

<sub>
This page has been adapted from
[a topic](https://forum.theotown.com/viewtopic.php?t=17795)
on the official TheoTown forum.
</sub>