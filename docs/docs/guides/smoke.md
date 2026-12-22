# Smoke

You can add one or multiple smoke sources to your plugin using the `smoke` attribute.
The attribute object itself is documented under [Smoke](../attribute-types/smoke.md). This guide covers the
built-in smoke objects.

!!! note
    The smoke attribute is a relatively old feature. For more powerful options, see [animations](animations.md).

## Using smoke

A smoke source is defined with an ID and a relative position:

```json
"smoke": [{"id": "$smoke07", "x": 13, "y": -14}]
```

The `id` defines which smoke object to use, and the tags `x` and `y` define the relative position of the smoke source on the building.

## Built-in smoke objects

The game defines the following smoke objects for you:

- `$smoke00`
  ![](../assets/guides/smoke/smoke00.png)
- `$smoke01`
  ![](../assets/guides/smoke/smoke01.png)
- `$smoke02`
  ![](../assets/guides/smoke/smoke02.png)
- `$smoke03`
  ![](../assets/guides/smoke/smoke03.png)
- `$smoke04`
  ![](../assets/guides/smoke/smoke04.png)
- `$smoke05`
  ![](../assets/guides/smoke/smoke05.png)
- `$smoke06`
  ![](../assets/guides/smoke/smoke06.png)
- `$smoke07`
  ![](../assets/guides/smoke/smoke07.png)
- `$watervapor00`
  ![](../assets/guides/smoke/watervapor00.png)
- `$qualm00`
  ![](../assets/guides/smoke/qualm00.png)

Most of the smokes don't make sense for a chimney on a normal house; you may use either `$smoke06` or `$smoke07` for such purpose.

## Smoke and rotation

Smoke objects do not support rotation. If you try to select a different smoke frame per rotation with
`"frame": 0` … `"frame": 3`, it will not work — you should use animations for that instead. Rotation-aware animations are covered in the
[multi-frame night animations guide](multi-frame-night-animations.md#rotatable_animations).

<sub>
This page has been adapted from
[a topic](https://forum.theotown.com/viewtopic.php?t=1337)
on the official TheoTown forum.
</sub>
