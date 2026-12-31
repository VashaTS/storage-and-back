# Storage & Back

<img src="docs/icon.png" width="128" align="right" alt="Storage & Back icon">

A small Fabric mod for Minecraft **26.3** and **26.2** that fills two gaps in vanilla crafting:

* **Storage** – compact storage blocks for items that don't have one (flint, sugar cane, charcoal, gunpowder, blaze rods, leather, feathers, ender pearls, rotten flesh, carrots, potatoes, beetroots and apples).
* **Back** – recipes that turn vanilla blocks back into the items they are crafted from (Block of Quartz → 4 Nether Quartz, Bricks → 4 Bricks, ...).

Every recipe was checked against the vanilla recipe list of both versions: none of them clash with an existing recipe, and nothing can be duplicated.
English, Polish, Simplified Chinese, German and French translations.

A **Storage & Back Guide** is crafted shapeless from 1 Book and 1 Flint Block. Right-click it to open a read-only illustrated guidebook: a two-page spread with clickable categories and entries, item icons, and visible crafting recipes. It covers every storage block, the back recipes, and the config toggles (English, Polish, Simplified Chinese, German and French), and appears in the **Storage & Back** creative tab.

<img src="docs/recipes/composites-v2/guide_book.png" width="528" alt="Storage & Back Guide crafting recipe">


## Storage blocks

Each block is crafted from 9 items in a full 3×3 grid, and crafts back into the same 9 items.
All of them are unlocked in the recipe book as soon as you pick up the item, appear in their own **Storage & Back** creative tab (with the guide book) and in **Building Blocks**,
and are tagged `c:storage_blocks/<item>` for other mods.

| | Block | Made from | Notes |
|---|---|---|---|
| <img src="https://raw.githubusercontent.com/VashaTS/storage-and-back/master/docs/icons-v2/flint_block.png" width="32" alt="Flint Block"> | **Flint Block** | 9 Flint | Stone-like, needs a pickaxe. |
| <img src="https://raw.githubusercontent.com/VashaTS/storage-and-back/master/docs/icons-v2/sugar_cane_bundle.png" width="32" alt="Sugar Cane Bundle"> | **Sugar Cane Bundle** | 9 Sugar Cane | Rotates like a log (axis pillar), burns, compostable. |
| <img src="https://raw.githubusercontent.com/VashaTS/storage-and-back/master/docs/icons-v2/charcoal_block.png" width="32" alt="Charcoal Block"> | **Charcoal Block** | 9 Charcoal | Furnace fuel: 16000 ticks (80 items), same as a Block of Coal. Burns. |
| <img src="https://raw.githubusercontent.com/VashaTS/storage-and-back/master/docs/icons-v2/gunpowder_block.png" width="32" alt="Gunpowder Block"> | **Gunpowder Block** | 9 Gunpowder | Falls like sand. Does **not** explode. |
| <img src="https://raw.githubusercontent.com/VashaTS/storage-and-back/master/docs/icons-v2/blaze_rod_bundle.png" width="32" alt="Blaze Rod Bundle"> | **Blaze Rod Bundle** | 9 Blaze Rods | Axis pillar, gives off a little light (level 5). Fuel: 21600 ticks (108 items). |
| <img src="https://raw.githubusercontent.com/VashaTS/storage-and-back/master/docs/icons-v2/leather_block.png" width="32" alt="Leather Block"> | **Leather Block** | 9 Leather | Soft, wool-like block with stitching. Burns. |
| <img src="https://raw.githubusercontent.com/VashaTS/storage-and-back/master/docs/icons-v2/feather_block.png" width="32" alt="Feather Block"> | **Feather Block** | 9 Feathers | Landing on it deals only 20% fall damage, like a hay bale. Burns. |
| <img src="https://raw.githubusercontent.com/VashaTS/storage-and-back/master/docs/icons-v2/ender_pearl_block.png" width="32" alt="Ender Pearl Block"> | **Ender Pearl Block** | 9 Ender Pearls | A cluster of 9 touching pearls (8 at the corners, 1 in the centre) that you can see between. Pearls only stack to 16, so this stores 9 per slot. |
| <img src="https://raw.githubusercontent.com/VashaTS/storage-and-back/master/docs/icons-v2/rotten_flesh_block.png" width="32" alt="Rotten Flesh Block"> | **Rotten Flesh Block** | 9 Rotten Flesh | Mob-farm storage. Compostable. |
| <img src="https://raw.githubusercontent.com/VashaTS/storage-and-back/master/docs/icons-v2/carrot_crate.png" width="32" alt="Carrot Crate"> | **Carrot Crate** | 9 Carrots | Wooden crate (axe). Burns, compostable. |
| <img src="https://raw.githubusercontent.com/VashaTS/storage-and-back/master/docs/icons-v2/potato_crate.png" width="32" alt="Potato Crate"> | **Potato Crate** | 9 Potatoes | Wooden crate (axe). Burns, compostable. |
| <img src="https://raw.githubusercontent.com/VashaTS/storage-and-back/master/docs/icons-v2/beetroot_crate.png" width="32" alt="Beetroot Crate"> | **Beetroot Crate** | 9 Beetroots | Wooden crate (axe). Burns, compostable. |
| <img src="https://raw.githubusercontent.com/VashaTS/storage-and-back/master/docs/icons-v2/apple_crate.png" width="32" alt="Apple Crate"> | **Apple Crate** | 9 Apples | Wooden crate (axe). Burns, compostable. |

<details>
<summary>Crafting table recipes</summary>

<p><strong>Flint Block</strong></p>

<p><img src="docs/recipes/composites-v2/flint_block.png" width="528" alt="Flint Block crafting recipe"></p>

<p><strong>Flint Block back into 9 Flint</strong></p>

<p><img src="docs/recipes/composites-v2/flint_from_flint_block.png" width="528" alt="Flint Block back into 9 Flint crafting recipe"></p>

<p><strong>Sugar Cane Bundle</strong></p>

<p><img src="docs/recipes/composites-v2/sugar_cane_bundle.png" width="528" alt="Sugar Cane Bundle crafting recipe"></p>

<p><strong>Sugar Cane Bundle back into 9 Sugar Cane</strong></p>

<p><img src="docs/recipes/composites-v2/sugar_cane_from_sugar_cane_bundle.png" width="528" alt="Sugar Cane Bundle back into 9 Sugar Cane crafting recipe"></p>

<p><strong>Charcoal Block</strong></p>

<p><img src="docs/recipes/composites-v2/charcoal_block.png" width="528" alt="Charcoal Block crafting recipe"></p>

<p><strong>Charcoal Block back into 9 Charcoal</strong></p>

<p><img src="docs/recipes/composites-v2/charcoal_from_charcoal_block.png" width="528" alt="Charcoal Block back into 9 Charcoal crafting recipe"></p>

<p><strong>Gunpowder Block</strong></p>

<p><img src="docs/recipes/composites-v2/gunpowder_block.png" width="528" alt="Gunpowder Block crafting recipe"></p>

<p><strong>Gunpowder Block back into 9 Gunpowder</strong></p>

<p><img src="docs/recipes/composites-v2/gunpowder_from_gunpowder_block.png" width="528" alt="Gunpowder Block back into 9 Gunpowder crafting recipe"></p>

<p><strong>Blaze Rod Bundle</strong></p>

<p><img src="docs/recipes/composites-v2/blaze_rod_bundle.png" width="528" alt="Blaze Rod Bundle crafting recipe"></p>

<p><strong>Blaze Rod Bundle back into 9 Blaze Rod</strong></p>

<p><img src="docs/recipes/composites-v2/blaze_rod_from_blaze_rod_bundle.png" width="528" alt="Blaze Rod Bundle back into 9 Blaze Rod crafting recipe"></p>

<p><strong>Leather Block</strong></p>

<p><img src="docs/recipes/composites-v2/leather_block.png" width="528" alt="Leather Block crafting recipe"></p>

<p><strong>Leather Block back into 9 Leather</strong></p>

<p><img src="docs/recipes/composites-v2/leather_from_leather_block.png" width="528" alt="Leather Block back into 9 Leather crafting recipe"></p>

<p><strong>Feather Block</strong></p>

<p><img src="docs/recipes/composites-v2/feather_block.png" width="528" alt="Feather Block crafting recipe"></p>

<p><strong>Feather Block back into 9 Feather</strong></p>

<p><img src="docs/recipes/composites-v2/feather_from_feather_block.png" width="528" alt="Feather Block back into 9 Feather crafting recipe"></p>

<p><strong>Ender Pearl Block</strong></p>

<p><img src="docs/recipes/composites-v2/ender_pearl_block.png" width="528" alt="Ender Pearl Block crafting recipe"></p>

<p><strong>Ender Pearl Block back into 9 Ender Pearl</strong></p>

<p><img src="docs/recipes/composites-v2/ender_pearl_from_ender_pearl_block.png" width="528" alt="Ender Pearl Block back into 9 Ender Pearl crafting recipe"></p>

<p><strong>Rotten Flesh Block</strong></p>

<p><img src="docs/recipes/composites-v2/rotten_flesh_block.png" width="528" alt="Rotten Flesh Block crafting recipe"></p>

<p><strong>Rotten Flesh Block back into 9 Rotten Flesh</strong></p>

<p><img src="docs/recipes/composites-v2/rotten_flesh_from_rotten_flesh_block.png" width="528" alt="Rotten Flesh Block back into 9 Rotten Flesh crafting recipe"></p>

<p><strong>Carrot Crate</strong></p>

<p><img src="docs/recipes/composites-v2/carrot_crate.png" width="528" alt="Carrot Crate crafting recipe"></p>

<p><strong>Carrot Crate back into 9 Carrot</strong></p>

<p><img src="docs/recipes/composites-v2/carrot_from_carrot_crate.png" width="528" alt="Carrot Crate back into 9 Carrot crafting recipe"></p>

<p><strong>Potato Crate</strong></p>

<p><img src="docs/recipes/composites-v2/potato_crate.png" width="528" alt="Potato Crate crafting recipe"></p>

<p><strong>Potato Crate back into 9 Potato</strong></p>

<p><img src="docs/recipes/composites-v2/potato_from_potato_crate.png" width="528" alt="Potato Crate back into 9 Potato crafting recipe"></p>

<p><strong>Beetroot Crate</strong></p>

<p><img src="docs/recipes/composites-v2/beetroot_crate.png" width="528" alt="Beetroot Crate crafting recipe"></p>

<p><strong>Beetroot Crate back into 9 Beetroot</strong></p>

<p><img src="docs/recipes/composites-v2/beetroot_from_beetroot_crate.png" width="528" alt="Beetroot Crate back into 9 Beetroot crafting recipe"></p>

<p><strong>Apple Crate</strong></p>

<p><img src="docs/recipes/composites-v2/apple_crate.png" width="528" alt="Apple Crate crafting recipe"></p>

<p><strong>Apple Crate back into 9 Apple</strong></p>

<p><img src="docs/recipes/composites-v2/apple_from_apple_crate.png" width="528" alt="Apple Crate back into 9 Apple crafting recipe"></p>

</details>

## Back recipes

One block (shapeless, anywhere in the grid) gives back the items it is made of:

| Block | Gives | |
|---|---|---|
| Block of Quartz | 4 Nether Quartz |  |
| Block of Amethyst | 4 Amethyst Shards | ⚖️ |
| Clay | 4 Clay Balls |  |
| Glowstone | 4 Glowstone Dust |  |
| Snow Block | 4 Snowballs |  |
| Honeycomb Block | 4 Honeycomb |  |
| Bricks | 4 Bricks |  |
| Nether Bricks | 4 Nether Bricks |  |
| Dripstone Block | 4 Pointed Dripstone |  |
| Prismarine | 4 Prismarine Shards |  |
| Prismarine Bricks | 9 Prismarine Shards |  |
| Dark Prismarine | 8 Prismarine Shards | (the black dye is lost) |
| Magma Block | 4 Magma Cream | ⚖️ |
| Sandstone | 4 Sand |  |
| Red Sandstone | 4 Red Sand |  |
| Nether Wart Block | 9 Nether Wart |  |

<details>
<summary>Crafting table recipes</summary>

<p><strong>Block of Quartz → 4 Nether Quartz</strong></p>

<p><img src="docs/recipes/composites-v2/quartz_from_quartz_block.png" width="528" alt="Block of Quartz → 4 Nether Quartz crafting recipe"></p>

<p><strong>Block of Amethyst → 4 Amethyst Shards</strong></p>

<p><img src="docs/recipes/composites-v2/amethyst_shard_from_amethyst_block.png" width="528" alt="Block of Amethyst → 4 Amethyst Shards crafting recipe"></p>

<p><strong>Clay → 4 Clay Balls</strong></p>

<p><img src="docs/recipes/composites-v2/clay_ball_from_clay.png" width="528" alt="Clay → 4 Clay Balls crafting recipe"></p>

<p><strong>Glowstone → 4 Glowstone Dust</strong></p>

<p><img src="docs/recipes/composites-v2/glowstone_dust_from_glowstone.png" width="528" alt="Glowstone → 4 Glowstone Dust crafting recipe"></p>

<p><strong>Snow Block → 4 Snowballs</strong></p>

<p><img src="docs/recipes/composites-v2/snowball_from_snow_block.png" width="528" alt="Snow Block → 4 Snowballs crafting recipe"></p>

<p><strong>Honeycomb Block → 4 Honeycomb</strong></p>

<p><img src="docs/recipes/composites-v2/honeycomb_from_honeycomb_block.png" width="528" alt="Honeycomb Block → 4 Honeycomb crafting recipe"></p>

<p><strong>Bricks → 4 Bricks</strong></p>

<p><img src="docs/recipes/composites-v2/brick_from_bricks.png" width="528" alt="Bricks → 4 Bricks crafting recipe"></p>

<p><strong>Nether Bricks → 4 Nether Bricks</strong></p>

<p><img src="docs/recipes/composites-v2/nether_brick_from_nether_bricks.png" width="528" alt="Nether Bricks → 4 Nether Bricks crafting recipe"></p>

<p><strong>Dripstone Block → 4 Pointed Dripstone</strong></p>

<p><img src="docs/recipes/composites-v2/pointed_dripstone_from_dripstone_block.png" width="528" alt="Dripstone Block → 4 Pointed Dripstone crafting recipe"></p>

<p><strong>Prismarine → 4 Prismarine Shards</strong></p>

<p><img src="docs/recipes/composites-v2/prismarine_shard_from_prismarine.png" width="528" alt="Prismarine → 4 Prismarine Shards crafting recipe"></p>

<p><strong>Prismarine Bricks → 9 Prismarine Shards</strong></p>

<p><img src="docs/recipes/composites-v2/prismarine_shard_from_prismarine_bricks.png" width="528" alt="Prismarine Bricks → 9 Prismarine Shards crafting recipe"></p>

<p><strong>Dark Prismarine → 8 Prismarine Shards</strong></p>

<p><img src="docs/recipes/composites-v2/prismarine_shard_from_dark_prismarine.png" width="528" alt="Dark Prismarine → 8 Prismarine Shards crafting recipe"></p>

<p><strong>Magma Block → 4 Magma Cream</strong></p>

<p><img src="docs/recipes/composites-v2/magma_cream_from_magma_block.png" width="528" alt="Magma Block → 4 Magma Cream crafting recipe"></p>

<p><strong>Sandstone → 4 Sand</strong></p>

<p><img src="docs/recipes/composites-v2/sand_from_sandstone.png" width="528" alt="Sandstone → 4 Sand crafting recipe"></p>

<p><strong>Red Sandstone → 4 Red Sand</strong></p>

<p><img src="docs/recipes/composites-v2/red_sand_from_red_sandstone.png" width="528" alt="Red Sandstone → 4 Red Sand crafting recipe"></p>

<p><strong>Nether Wart Block → 9 Nether Wart</strong></p>

<p><img src="docs/recipes/composites-v2/nether_wart_from_nether_wart_block.png" width="528" alt="Nether Wart Block → 9 Nether Wart crafting recipe"></p>

</details>

⚖️ = balancing change. Amethyst Blocks generate in geodes and Magma Blocks generate in huge amounts in the Nether,
so these two recipes make Amethyst Shards and Magma Cream much easier to get. They can be turned off in the config.

## Config

`config/storageback.json` (created on first start), also editable in game with **Mod Menu** + **Cloth Config** (both optional):

| Option | Default | What it does |
|---|---|---|
| `balancingChanges` | `true` | **Balancing changes.** `false` removes the *Amethyst Block → 4 Amethyst Shards* and *Magma Block → 4 Magma Cream* recipes. |
| `backRecipes` | `true` | **Back recipes.** `false` removes all the back recipes listed above. Storage blocks are not affected. |

Recipes are server data, so:

* The values are read when the world / server loads its data. After changing them, run **`/reload`** (or leave and rejoin a singleplayer world). The recipe book updates after the reload.
* In singleplayer the Mod Menu screen changes your own `config/storageback.json`, which is the file the built-in server uses.
* On a **dedicated server** edit the server's `config/storageback.json`, then `/reload` or restart. The client's settings don't matter there.

The toggles are implemented as a Fabric resource condition (`storageback:config`) in `fabric:load_conditions`, so data packs can use it too.

## Installation

* Fabric Loader 0.20.1+ and **Fabric API**.
* Optional: [Mod Menu](https://modrinth.com/mod/modmenu) and [Cloth Config](https://modrinth.com/mod/cloth-config) for the config screen.
* The mod adds blocks, so it is needed **on both the server and every client**.

## Screenshots

![Every block](docs/screenshots/wall.png)
![Storage wall from the side](docs/screenshots/wall_angle.png)
![Crates](docs/screenshots/crates.png)
![Sugar cane and blaze rod bundles](docs/screenshots/bundles.png)
![Flint, charcoal, gunpowder, ender pearl, leather, feather and rotten flesh blocks](docs/screenshots/materials.png)
![Config screen (Mod Menu + Cloth Config)](docs/screenshots/config.png)

## Building

Branches: `master` → Minecraft 26.3, `26.2` → Minecraft 26.2. Java 25.

```
./gradlew build                                      # jar in build/libs, also runs the server game tests
SDL_VIDEODRIVER=offscreen ./gradlew runClientGameTest # real client: builds scenes and saves screenshots
python3 tools/gen_data.py      # regenerates blockstates, models, recipes, advancements, loot tables, tags, lang (also rebuilds the 9-pearl model)
python3 tools/check_lang.py    # fails if zh_cn.json, de_de.json, fr_fr.json and en_us.json do not have the same keys (also run by ./gradlew build)
python3 tools/gen_pearl_model.py # just the Ender Pearl Block 3D model and texture
python3 tools/gen_textures.py  # regenerates the block textures
python3 tools/gen_icon.py      # regenerates the mod icon and the docs/icons table icons
```

The server game tests check that all 43 recipes and their recipe-book advancements load, that every recipe grid matches
**only** its own recipe among all crafting recipes of the game, that turning *Balancing changes* off and reloading removes exactly
the two recipes, and the block properties (fuel, flammability, composting, falling, light).

## License

MIT
