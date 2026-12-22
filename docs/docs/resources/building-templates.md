# Building templates

When you draw a building, its base plate should line up with the game's own grid so that the finished plugin looks and behaves like a native building. The templates on this page provide the base plate outlines for every supported building size.

When creating a building with a template:

- Don't change the width of the image.
- You can adjust the height, but pay attention that the base should always touch the bottom edge so that the pivot point can be calculated correctly.

## Square templates

| Template | Image |
| --- | --- |
| 1x1 | ![](../assets/resources/building-templates/1x1.png) |
| 2x2 | ![](../assets/resources/building-templates/2x2.png) |
| 3x3 | ![](../assets/resources/building-templates/3x3.png) |
| 4x4 | ![](../assets/resources/building-templates/4x4.png) |
| 5x5 | ![](../assets/resources/building-templates/5x5.png) |
| 6x6 | ![](../assets/resources/building-templates/6x6.png) |
| 7x7 | ![](../assets/resources/building-templates/7x7.png) |
| 8x8 | ![](../assets/resources/building-templates/8x8.png) |

A 1x1 base is 32 pixels wide. It is 16 pixels high for a just-flat tile, and a normal building can be up to 256 pixels high.

## Maximum size

8x8 is the maximum size for regular buildings. Other than for RCI buildings, there is no hard-coded limitation, so parks and decorations can technically be larger.

If you want to create a building bigger than 8x8, consider splitting it up into smaller buildings instead.

## Non-square templates

Since version 1.12.26 you can also define buildings with a non-square ground plane. See the [non-square buildings guide](../guides/non-square-buildings.md) for the requirements and caveats of such buildings. Here are a few example templates:

| Template | Image |
| --- | --- |
| 1x2 | ![](../assets/resources/building-templates/1x2.png) |
| 2x3 | ![](../assets/resources/building-templates/2x3.png) |
| 2x4 | ![](../assets/resources/building-templates/2x4.png) |
| 3x4 | ![](../assets/resources/building-templates/3x4.png) |
| 3x5 | ![](../assets/resources/building-templates/3x5.png) |
| 3x6 | ![](../assets/resources/building-templates/3x6.png) |

## Using the templates

The templates are free to use, because you are just using them as building borders. However, if you use frames of the [world texture](world-texture.md) in your artwork, you should give credit — follow the rules on the world texture page.

These are image templates for drawing bases. If you are looking for code templates that help you avoid duplicating JSON definitions, see the [templates guide](../guides/templates.md) instead.

<sub>
This page has been adapted from
[a topic](https://forum.theotown.com/viewtopic.php?t=3207)
on the official TheoTown forum.
</sub>
