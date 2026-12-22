# Upgrades

Upgrades are optional additions that players can buy for an existing building to enhance it — the classic example is a waterslide upgrade for a pool. You define them with the `upgrades` attribute of a building.

## Adding an upgrade

This is how an upgrade may look in a plugin:

```json
[
  {
    "id": "$sample.plugin.unique.id.park00",
    "type": "park",
    "author": "Lobby & theotheoderich",
    "width": 1,
    "height": 1,
    "frames": [{
      "bmp": "sample_bmp.png"
    }],
    "influence park": 40,
    "upgrades": [{
      "id": "$sample.plugin.unique.id.park01",
      "frames": [{
        "bmp": "someupgrade_bmp.png"
      }],
      "price": 2000,
      "monthly price": 20,
      "influence park": 20
    }]
  }
]
```

This adds `$sample.plugin.unique.id.park01` to our park. Upgrades can use the same functions like normal buildings. A few notes:

- The upgrade frame should have the same resolution as the building, but the height can be different.
- An upgrade does not require frames — you may write `"frames": []` if the upgrade only changes values.

## What an upgrade changes

When an upgrade is applied, its `price`, `monthly price`, `water`, `power` and influence values are **added** to the corresponding values of the building — negative values subtract from it. You can also provide animations as for regular buildings, but no smoke.

An upgrade can have its own `title` and `text`. They are shown when that particular upgrade is selected and do not affect the title and text of the building itself.

To make upgrades mutually exclusive, set `"only one": true` in an upgrade. This states that no other upgrade may be active at the same time. The game uses this, for example, for the radio station where you can only select one program at the same time:

```json
"upgrades": [
  {
    "id": "$radiostation_program00",
    "title": "Program A",
    "only one": true,
    "frames": [{"bmp": "programA.png"}]
  },
  {
    "id": "$radiostation_program01",
    "title": "Program B",
    "only one": true,
    "frames": [{"bmp": "programB.png"}]
  }
]
```

Note that `provide aspect` does not work with upgrades — CommanderABab found that upgrades only affect values like influences, price and monthly price.

## Rotation-aware upgrades

Upgrades are not rotation aware on their own. To support rotation awareness, define a rotation aware animation draft and reference it from the upgrade's `animation` attribute:

```json
[
  {
    "id": "PiazzaMoroSpoglia_upgrade00",
    "type": "animation",
    "frames": [
      {"bmp": "PiazzaMoroL5.png"},
      {"bmp": "PiazzaMoroL6.png"},
      {"bmp": "PiazzaMoroL7.png"},
      {"bmp": "PiazzaMoroL8.png"}
    ],
    "rotation aware": true
  },
  {
    "id": "PiazzaMoroSpoglia",
    "type": "park",
    "title": "Piazza Aldo Moro Coccaglio (Bs)",
    "text": "Piazza",
    "width": 4,
    "height": 4,
    "rotation aware": true,
    "frames": [
      {"bmp": "PiazzaMoroL4.png"},
      {"bmp": "PiazzaMoroL3.png"},
      {"bmp": "PiazzaMoroL2.png"},
      {"bmp": "PiazzaMoroL1.png"}
    ],
    "upgrades": [{
      "id": "PiazzaMoroPiante",
      "title": "Piazza Aldo Moro Coccaglio (Bs)",
      "text": "Adding trees to keep your citizens cool in summer",
      "frames": [null], // no own frames, the animation draws the upgrade
      "animation": [{"id": "PiazzaMoroSpoglia_upgrade00", "x": 0, "y": 0}]
    }]
  }
]
```

## What upgrades cannot do

An upgrade cannot change the type of the building. If you need to turn a building into a completely different one, you can use [fun](fun/fun-basics.md) to replace it instead:

```json
"fun": [{
  "actions": [
    {"type": "remove"},
    {"type": "build", "id": "newBuildingId"}
  ]
}]
```

When replacing a building with an RCI building this way, you may have to build the needed zone first and set `"needs road": false` in the RCI building. Similarly, an upgraded building cannot act as a car spawner on its own.

## Requiring an upgrade

The [UPGRADE](../attribute-types/requirement/types/upgrade.md) requirement type lets a building require one of its own upgrades to be applied:

```json
"requirements": [
  {
    "type": "UPGRADE",
    "id": "$building_upgrade_00"
  }
]
```

!!! warning
    This only works in the context of the building that has the upgrade — a building cannot require another building to have an upgrade.

<sub>
This page has been adapted from
[a topic](https://forum.theotown.com/viewtopic.php?t=3267)
on the official TheoTown forum.
</sub>
