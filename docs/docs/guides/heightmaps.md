# Heightmaps

!!! info "Added in version 1.12.47"

![](../assets/guides/heightmaps/preview.png)

You have been able to generate cities or regions from heightmap images for quite
some time already (for an explanation of the concept see
[this topic](https://forum.theotown.com/viewtopic.php?t=10039) on the forum).
Since version 1.12.47, heightmaps can also be defined as part of a plugin.

## Step 1: Obtain a heightmap image

First, you need a heightmap image. One can be generated using the following service:
<https://tangrams.github.io/heightmapper/>

![](../assets/guides/heightmaps/map.jpg){: style="width:50%;"}

After exporting, the image was converted to a 512×512 JPG, which is more than
sufficient for this purpose.

## Step 2: Define the heightmap in JSON

Next, create a JSON file with the following content:

```json
[
  {
    "id": "$heightmap_london00",
    "type": "heightmap",
    "title": "London",
    "file": "london.jpg"
  }
]
```

Make sure the JSON file and the image file are placed in the same plugin
directory.

## Step 3: Use it in-game

Once the plugin is in the plugins folder, the heightmap will automatically
become available when creating a new city or region in the game:

![](../assets/guides/heightmaps/builtin.png){: style="width:50%;"}

That's it — your custom heightmap is now ready to use.

The complete example plugin from the topic:

[:material-file-download: london.zip](../assets/guides/heightmaps/london.zip)

<sub>
This page has been adapted from
[a topic](https://forum.theotown.com/viewtopic.php?t=29044)
on the official TheoTown forum.
</sub>