# Fun

The `fun` attribute is TheoTown's built-in way to make buildings and roads react to their environment. With fun you can write plugins that react to user input, build things, destroy things, play sound and much more.

Fun is really powerful but complex at the same time. It works with **conditions** and **actions**: a condition describes *when* something should happen, and the action list describes *what* should happen. The game evaluates the conditions for you and executes the actions of the transitions that hold true.

## Where fun fits

A fun array can only be defined within a context, that means you can only define and use it from within a building or road plugin. Different attributes decide when the fun is evaluated:

- `"fun"` — evaluated for each building/road that is placed on the map, on a daily basis.
- `"on click fun"` — evaluated when the user taps a building or road.
- `"random fun"` — evaluated daily, regardless of whether there are real instances of this building/road. The context (that is, x and y) is chosen randomly, which is useful to spawn stuff from nowhere.
- `"on built fun"` — evaluated once the build time of the building has finished.

You can define several of these in a single plugin, for example daily transitions as well as touch sensitive transitions.

## A first example

The fun array is an array of so called *transitions*. Each transition pairs a condition with a list of actions:

```json
"fun": [
  {
    "condition": {"type": "building", "frame": 0},
    "actions": [
      {"type": "frame", "frame": 1}
    ]
  }
]
```

This transition switches a building to frame 1 once it was placed with frame 0. If the condition evaluates to true, the actions are executed; if it is false, nothing happens.

The full [conditions and actions reference](conditions-and-actions.md) lists everything the game understands, and [variables](variables.md) explains how your plugins can share state with each other.

## In this section

- [Fun basics](fun-basics.md) — the condition/action model, evaluation behavior and worked examples.
- [Conditions and actions](conditions-and-actions.md) — reference of all documented conditions and actions.
- [Variables](variables.md) — regular and virtual variables, with examples.
- [Detect firework wires using Fun](detect-firework-wires-with-fun.md) — a small tutorial that uses fun to react to firework wires.

<sub>
This page has been adapted from
[a topic](https://forum.theotown.com/viewtopic.php?t=5016)
on the official TheoTown forum.
</sub>