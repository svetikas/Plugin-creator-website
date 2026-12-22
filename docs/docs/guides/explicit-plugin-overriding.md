# Explicit plugin overriding

To avoid problems that result from accidentally overriding another plugin, the
game forbids draft overriding unless you explicitly request it.

Overriding means replacing a draft that already exists — for example one defined
by the game itself or by another plugin — by defining a draft with the same ID.
If your plugin should really do that, add the following flag to the overriding
draft:

```json
[
  {
    // Same id as the draft you want to replace
    "id": "$same_id_as_the_overridden_draft00",
    "override": true
  }
]
```

You only have to use this flag if you really want to override another plugin.
If you use the same ID as an existing plugin by accident, you will be notified about that fact so you can fix it.

<sub>
This page has been adapted from
[a topic](https://forum.theotown.com/viewtopic.php?t=3240)
on the official TheoTown forum.
</sub>