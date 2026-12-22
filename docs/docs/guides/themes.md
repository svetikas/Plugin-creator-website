# Themes

!!! info "Added in version 1.12.95"

![](../assets/guides/themes/preview.png){: style="width:100%;"}

TheoTown supports custom user interface themes through plugins. Themes can
change the appearance of menus, dialogs, buttons, text and other interface
elements without modifying the game itself.

## Creating your first theme

A theme is defined like other TheoTown plugin drafts using JSON. Here is a
simple dark theme with purple accents:

```json
[
  {
    "id": "$my_purple_theme",
    "type": "theme",
    "title": "Purple Night",
    "text": "A dark interface with purple accents.",
    "dark": true,

    "text color": "#FFFFFF",
    "secondary text color": "#BBBBCC",
    "accent text color": "#CC99FF",

    "background color": "#191525",
    "menu background color": "#242035",
    "menu item color": "#322B48",
    "menu text color": "#FFFFFF",

    "window title color": "#CC99FF",
    "selected text color": "#FFFFFF"
  }
]
```

Save the JSON file as part of your plugin. The game recognizes the
`"type": "theme"` property automatically. Once installed, the theme appears
under **Settings → User Interface → Theme** and can then be selected like
TheoTown's built-in themes.

## Using an existing theme as a base

You do not need to define every property yourself. Use `"dark": true` to use
TheoTown's dark appearance as the base, or `"dark": false` to use the light
appearance.

A theme can also use another theme as its base:

```json
{
  "id": "$my_blue_theme",
  "type": "theme",
  "title": "Blue Night",
  "base": "$my_purple_theme",
  "accent text color": "#66AAFF"
}
```

Only properties explicitly defined by your theme are changed. Everything else
keeps the appearance of the selected base. This makes simple color variations
very easy to create.

## Available color properties

**General interface colors**

- text color
- selected text color
- secondary text color
- accent text color
- red text color
- green text color
- yellow text color
- orange text color
- background color
- button text color *(added in 1.12.98)*
- gold button text color *(added in 1.12.98)*
- green button text color *(added in 1.12.98)*

**Menus and windows**

- menu background color
- menu item color
- menu title color
- menu text color
- window title color
- item background color 0
- item background color 1

**City information indicators**

- indicator rank color
- indicator text color
- indicator text green color
- indicator text red color
- indicator text yellow color
- indicator text uber color
- indicator selection color

Usually you only want to change a few colors of the base theme.

!!! info "Added in version 1.12.98"
    Theme colors support transparency using the format `#AARRGGBB`. If `AA` is
    omitted, `FF` (fully opaque) is assumed. Note that transparency cannot be
    supported everywhere and may not resolve all readability issues.

## Customizing interface graphics

More advanced themes can also replace graphics used by the interface. This
includes:

- checkbox off frame
- checkbox on frame
- radio off frame
- radio on frame
- close button frame

These are configured using frame properties.

### Nine-patches

![](../assets/guides/themes/ninepatch.png){: style="width:100%;"}

Many interface elements use **nine-patch rendering**. A nine-patch consists of
nine image sections arranged in a 3×3 grid. This allows elements such as windows
and buttons to be resized without stretching their corners. The patches may have
non-uniform sizes, but each border must have constant thickness.

Supported nine-patch properties include:

- panel frames
- window frames
- button frames
- button down frames
- button marked frames
- button blue frames
- button blue down frames
- list item frames
- list item selected frames
- list box frames
- notification bar frames
- progress bar frames
- progress bar filled frames
- rect frames
- rect shadow frames
- white rect frames
- white rect bordered frames
- white rect empty frames
- indicator frames

Each nine-patch definition requires at least nine consecutive frames. Golden and
green button states can additionally be customized using `button gold frames`
and `button green frames`. These properties may contain multiple groups of nine
frames.

If you are new to TheoTown's frame system, starting with color customization is
recommended before replacing interface graphics.

## Demo theme

The original topic provides a **Dark Teal** demo plugin. It contains a complete
working theme that demonstrates the basic structure, color properties and UI
customization options:

[:material-file-download: dark_teal_theme.zip](../assets/guides/themes/dark_teal_theme.zip)

The easiest way to get started is to make a copy of the plugin, change its
*id*, *title* and colors, and then experiment with the remaining properties.

**Important:** always give your modified theme its own unique ID before
publishing it.

## Testing your theme

It is worth testing these areas in particular:

- Main menu and settings
- Building selection
- City information and statistics
- Budget window
- Plugin Store
- Confirmation dialogs
- Notifications

If something does not look right, adjust the corresponding properties and reload
the plugin.

## Modifying colors via scripting

!!! info "Added in version 1.12.98"

Starting with version 1.12.98, Lua scripts can modify theme colors dynamically
using the [script:applyTheme(themeId, dark)](https://doc.theotown.com/modules/Script.html#script:applyTheme)
callback. It is called immediately after a theme is applied. Changes made
through scripting do not modify the underlying theme definition.

For example, the following code changes the primary text color to red:

```lua
function script:applyTheme(themeId, dark)
    if themeId ~= draft:getId() then
        return
    end
    Color.TEXT = Util.color2hex(255, 0, 0) -- Same as 'FF0000'
end
```

Theme plugins should only modify their own colors. Therefore, always check the
theme ID before applying any changes, as demonstrated above.

<sub>
This page has been adapted from
[a topic](https://forum.theotown.com/viewtopic.php?t=30530)
on the official TheoTown forum.
</sub>