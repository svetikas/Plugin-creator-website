# Roads

Roads are the backbone of every TheoTown city: they connect buildings, carry traffic and — with a bit of extra graphics — can even cross water and uneven terrain as bridges.

![](../assets/guides/roads/road-preview.png){: .img-full}

This page is based on the "Roads" tutorial by Lobby, extended by Lobby's "Higher level bridges" tutorial and Hadestia's "[1.10.15] Road curves/diagonal" tutorial.

## The basic road definition

A road draft is defined with `"type": "road"`. The minimum you need is a set of 16 frames that cover all road alignments, each 32x16 pixels:

```json
[
  {
    "id": "$testroad00",
    "type": "road",
    "level": 1,
    "speed": 2.0,

    // 16 frames of 32x16 pixels, loaded from a single image
    "frames": [{"bmp": "road.png", "w": 32, "h": 16, "count": 16}],

    "price": 50,
    "monthly price": 2
  }
]
```

Note how multiple frames can be referenced from one image by providing the values `w` (frame width in pixels), `h` (frame height in pixels) and `count` (number of frames to extract from left to right).

Two values are worth highlighting:

- `level` determines whether this road overrides other road types. Every road has its own level and can only override roads which have a lower level.
- `speed` determines how fast cars will drive on this road. For reference, the slowest road in the game has speed 1.0 and the fastest has speed 5.0.

Roads also have a `width` (default 1) which is the number of lanes that are built at the same time from the road tool. The height of a road stays at 1 — width is what you increase for multi-lane roads such as highways and alleys.

## Frame order and layout

The 16 road frames follow a specific order that the game expects. The orientation of each tile is fixed, so the safest way to draw your own road is to use the frame strip below as a template:

![](../assets/guides/roads/road-frames.png){: .img-crisp .img-checkered .img-full}

One-way roads are the exception: if you set `"one way": true` you have to provide **64** frames instead of 16. The first 16 frames are used for the SOUTH_EAST alignment, the next 16 for NORTH_EAST, then NORTH_WEST and finally SOUTH_WEST. You can save texture space by repeating the same 16 frames four times and instead use `"one way frames"` — four overlay frames in the order SOUTH_EAST, NORTH_EAST, NORTH_WEST, SOUTH_WEST — to mark the alignment.

## Optional road attributes

There's a number of optional values you might provide:

- `auto join` (default `true`) — whether neighboring roads should be joined automatically. May be useful for roads with multiple lanes.
- `allow bus` (default `true`) — determines whether bus stops may be placed on this road.
- `allow transfer` (default `true`) — determines whether buildings have a road connection if they are nearby.
- `allow crossing` (default `true`) — whether the road tool should allow X crossings. We discourage you to use it as it's no fun for the player.
- `one way` (default `false`) — cars can only drive into one direction; see the frame layout above.
- `one way frames` (default empty) — for one ways only, see above.
- `overrunnable` (default `true`) — for one ways only. If true, cars may overrun others on this one way.
- `width` (default 1) — number of lanes built at the same time.
- `decoration buildings` (default empty) — only used if width is odd and greater than 2. An array of IDs of 1x1 sized decoration buildings; for example the default alley uses `"$decoroad00"`.
- `connectable` (default `true`) — if true, this road can connect to neighbor cities.
- `pile distant` (default 2) — the intended distance between piles if you use bridges.
- `enter speed` / `exit speed` (default 1.0) — float values multiplied to the speed of incoming/outgoing cars.
- `speed winter` (default `speed`) — the speed on this road when winter is active.
- `parcel speeds` — like `speed`, but per tile and per parcel. You provide an array of float multipliers; if too few factors are supplied, numbers are reused. The order of the four parcels of a tile is: 0 - left, 1 - bottom, 2 - top, 3 - right. Common array lengths are 4 (same speeds for all tiles), 64 (all parcels of all tiles individually) and 256 (one way roads, per direction). Example: `"parcel speeds": [1, 2, 2, 1]`.

### Traffic lights

If you don't provide any frames for `traffic lights` your road won't have any. The values `green phase` and `yellow phase` indicate the phase length in milliseconds (1000 ms = 1 s).

```json
"traffic lights": [{"bmp": "tf.png", "w": 32, "h": 32, "count": 4}],
"green phase": 3000,
"yellow phase": 500
```

## Bridges

If you want your road to have a bridge, you also have to provide bridge graphics. The ordering of the frames is important, and the number of frames must be a multiple of the frames per bridge type. If you provide 24 frames with 12 frames per bridge type, for example, your road will have two types of bridges.

![](../assets/guides/roads/bridge-frames-12.png){: .img-crisp .img-checkered .img-full}

The basic bridge frame strip (12 frames of 32x48 pixels each):

```json
"bridge frames": [{"bmp": "bridge.png", "w": 32, "h": 48, "count": 12}],
"bridge height": 12,
"frames per bridge": 12,
"bridge price": 200
```

You can set a higher `frames per bridge` value using 12, 16, 18 or 20, depending on how many frames you want to provide per bridge. Providing more frames gives you more flexibility on how the bridge will look:

```text
At least 12 frames per bridge
16 to provide ramp graphics which will be used for bridges starting from ground
18 to support "mid" pile frames
20 to support top pile frames

Frame usage:
0-3: slopes
4-7: small railings
8-9: piles
10-11: piles on water (only used on lowest part)
12-13: pile frames for mid part (and top if not provided) (if frames >= 18)
14-15: pile frames for top part (if frames >= 20)
last 4 frames: ramp under road for bridge slopes starting at level 0 (if frames >= 16)
```

A few things to keep in mind:

- The `bridge height` is more or less fixed to 12 pixels since terrain was added to the game, so that bridges are compatible with terrain. Changing that coupling is likely to break something. Cars climb the ramps by 12 pixels anyway, no matter which bridge height value you set.
- The total number of bridge frames you provide must be a multiple of `frames per bridge`.
- For recent versions the road on the ramp needs one additional line of pixels on the top end to cover specific transitions between slopes and none slopes.

## Higher level bridges

In order to support higher level bridges you have to provide separate frames for the ramp, so there's a total of **16 frames per bridge**:

![](../assets/guides/roads/bridge-frames-16.png){: .img-crisp .img-checkered .img-full}

The 16-frame bridge strip with ramp graphics (32x48 pixels each):

```json
"bridge frames": [{"bmp": "bridge_frames.png", "w": 32, "h": 48, "count": 16}],
"bridge height": 12,
"frames per bridge": 16  // tell the game that there are 16 instead of 12 frames for each bridge type
```

The game will allow higher level bridges for any roads that provide 16 frames per bridge as shown above. You might have to adjust your piles to be stackable. The old ramps used a visual trick to mimic 12 pixel height bridges; that technique isn't stackable, so the ramp frames were redrawn to be actually 12 pixels in height.

You can manually set the maximum bridge level using `"max level": 3` in your road code — 3 is the default for roads that provide 16 frames.

## Terrain: slopes and seawalls

Since terrain was added you can specify your own frames that will be used for roads that are placed directly onto slopes:

```json
"slope frames": [
  {"x": 120, "y": 311, "w": 32, "h": 32, "count": 4, "offset x": 2048, "offset y": 1024}
]
```

![](../assets/guides/roads/slope-frames.png){: .img-crisp .img-checkered .img-full}

By default the game will use the frames provided for flat road and squeeze them onto the slope. Alternatively, if provided, the ramps of the bridge(s) will be used.

Seawalls at the water's edge are drawn automatically by the game when something is built on water's edge or on a slope, so you don't have to provide frames for them.

## Diagonal roads

!!! info "Added in version 1.10.15"

To make a road frame switch from curve to diagonal you need frames for the regular road (curved/edged) and for the diagonal road:

![](../assets/guides/roads/regular-frames.png){: .img-crisp .img-checkered .img-full}

![](../assets/guides/roads/diagonal-frames.png){: .img-crisp .img-checkered .img-full}

All we need to do is provide two road objects: the first one for the diagonal and the second one for the regular road. We need to initialize the diagonal road **first** to avoid a missing error, so the JSON may look like:

```json
[
  // ROAD TEMPLATE (shared attributes, see our templates guide)
  {
    "id": "$diagonal_road_template00",
    "type": "template",
    "level": 1,
    "traffic lights": [
      {"bmp": "trafficlights.png", "w": 32, "count": 4}
    ],
    "price": 20,
    "monthly price": 1,
    "title": "diagonal test",
    "text": "Road for diagonal road test."
  },
  // DIAGONAL ROAD
  {
    "hidden": true, // optional if we want to hide this
    "level": 2,
    "id": "$diagonal_road_diagonal00",
    "template": "$diagonal_road_template00",
    "type": "road",
    "draw ground": true,
    "speed": 3,
    "frames": [
      {"bmp": "diagonal.png", "w": 32, "count": 16}
    ],
    "allow diagonal": true // [important] this will make car frames switch from regular to diagonal on curves
  },
  // REGULAR ROAD
  {
    "id": "$diagonal_road00",
    "template": "$diagonal_road_template00",
    "type": "road",
    "speed": 2,
    "frames": [
      {"bmp": "regular.png", "w": 32, "count": 16}
    ],
    "diagonal road": "$diagonal_road_diagonal00",
    // [important] with this attribute we can call the diagonal frames of this road by its id,
    // this is for if users build this road using the diagonal marker

    "meta": {
      "tags": {
        "tool": {
          "marker": "pipe"
        }
      }
    } // a meta for the road marker when building diagonal
  }
]
```

This feature also works for roads with width 2, but we need to click the "1" road tool first in order to show the marker and build the diagonal.

## Related guides

- [Road tunnels](road-tunnels.md) — add tunnel support to your road.
- [Road decorations](road-decorations.md) — attach decorations on top of any road.

<sub>
This page has been adapted from topics
[1](https://forum.theotown.com/viewtopic.php?t=2964), [2](https://forum.theotown.com/viewtopic.php?t=6217), [3](https://forum.theotown.com/viewtopic.php?t=14219)
on the official TheoTown forum.
</sub>