# Community-made tools

The community has built a number of tools that make plugin creation easier — animation editing, Lua development helpers and linting. All of them are shared on the official forum and some of them are additionally shared here.

## Animation Dev Tool (website)

A website by dnswodn where you can adjust the position of animations conveniently: import your building and animation frames, set the building width and height, and read out the animation origin.

:link: [**Animation Dev Tool website**](https://9rm.uk/theotown/plugin/animation-dev-en.html)

![](../assets/resources/tools/animation-dev-website.png)

Source topic: [Animation Dev Tool Website](https://forum.theotown.com/viewtopic.php?t=28617)

## Animation Dev Tool (plugin)

An open-source Lua plugin by ian` that helps to create massive light definitions and other animations in game. It requires TheoTown version 1.9.37 or newer; download the latest version from the plugin store, or get the source on [GitHub](https://github.com/dist-ian/AnimationDevTool).

![](../assets/resources/tools/animation-dev-tool.png)

Source topic: [Animation Dev Tool (Open Source)](https://forum.theotown.com/viewtopic.php?t=12453)

## LibArea

LibArea is a selection-area library for Lua plugins by dnswodn. It lets users interactively add vertices on the map, automatically computes all tiles covered by the resulting polygon, and renders the selection in real time. It ships with a small GUI (a "Confirm" button and a "Back" button) and exposes a Lua API for reading vertices, origin and selection coordinates.

Source topic: [LibArea — a selection-area library for Lua plugins](https://forum.theotown.com/viewtopic.php?t=30897)

## Typehints and documentation in VSCode

A script by erksmit that turns the Lua docs into EmmyLua notations, so that VSCode can show TheoTown API documentation while you type. You get:

- Autofill when typing.
- Type hints on return values.
- Documentation when hovering over API functions, including information about parameter and return types.

![](../assets/resources/tools/typehints-autofill.png)

![](../assets/resources/tools/typehints-documentation.png)

Source topic: [Typehints and documentation in vscode](https://forum.theotown.com/viewtopic.php?t=14299)

## Luacheck linting for TheoTown

Luacheck is a linter for Lua. By default it flags every TheoTown global as a warning; the `.luacheckrc` config file shared by Bearbear76 teaches Luacheck all the TheoTown-specific globals, so only real problems are reported.

![](../assets/resources/tools/luacheck-after.png)

Source topic: [Luacheck linting for TheoTown](https://forum.theotown.com/viewtopic.php?t=11437)

<sub>
This page has been adapted from
multiple topics
on the official TheoTown forum.
</sub>
