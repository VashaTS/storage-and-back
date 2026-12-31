#!/usr/bin/env python3
"""Generates blockstates, models, item definitions, loot tables, recipes, recipe advancements, tags and lang files (English, Polish, Simplified Chinese, German, French).
Run from the repository root: python3 tools/gen_data.py  (textures: tools/gen_textures.py).
The guide book texture is assets/storageback/textures/item/guide_book.png (not regenerated here)."""
import json, os, shutil

NS = "storageback"
RES = "src/main/resources"
A = f"{RES}/assets/{NS}"
D = f"{RES}/data/{NS}"

# id, ingredient item, model kind (cube | column), tool tag, EN name, PL name
BLOCKS = [
    ("flint_block", "flint", "cube", "pickaxe", "Flint Block", "Blok krzemienia"),
    ("sugar_cane_bundle", "sugar_cane", "pillar", "hoe", "Sugar Cane Bundle", "Snopek trzciny cukrowej"),
    ("charcoal_block", "charcoal", "cube", "pickaxe", "Charcoal Block", "Blok węgla drzewnego"),
    ("gunpowder_block", "gunpowder", "cube", "shovel", "Gunpowder Block", "Blok prochu"),
    ("blaze_rod_bundle", "blaze_rod", "pillar", "pickaxe", "Blaze Rod Bundle", "Wiązka płomiennych różdżek"),
    ("leather_block", "leather", "cube", "hoe", "Leather Block", "Blok skóry"),
    ("feather_block", "feather", "cube", "hoe", "Feather Block", "Blok piór"),
    ("ender_pearl_block", "ender_pearl", "pearls", "pickaxe", "Ender Pearl Block", "Blok pereł Kresu"),
    ("rotten_flesh_block", "rotten_flesh", "cube", "hoe", "Rotten Flesh Block", "Blok zgniłego mięsa"),
    ("carrot_crate", "carrot", "column", "axe", "Carrot Crate", "Skrzynka marchewek"),
    ("potato_crate", "potato", "column", "axe", "Potato Crate", "Skrzynka ziemniaków"),
    ("beetroot_crate", "beetroot", "column", "axe", "Beetroot Crate", "Skrzynka buraków"),
    ("apple_crate", "apple", "column", "axe", "Apple Crate", "Skrzynka jabłek"),
]
ZH_BLOCKS = {
    "flint_block": "燧石块",
    "sugar_cane_bundle": "甘蔗捆",
    "charcoal_block": "木炭块",
    "gunpowder_block": "火药块",
    "blaze_rod_bundle": "烈焰棒捆",
    "leather_block": "皮革块",
    "feather_block": "羽毛块",
    "ender_pearl_block": "末影珍珠块",
    "rotten_flesh_block": "腐肉块",
    "carrot_crate": "胡萝卜箱",
    "potato_crate": "马铃薯箱",
    "beetroot_crate": "甜菜根箱",
    "apple_crate": "苹果箱",
}
DE_BLOCKS = {
    "flint_block": "Feuersteinblock",
    "sugar_cane_bundle": "Zuckerrohrbündel",
    "charcoal_block": "Holzkohleblock",
    "gunpowder_block": "Schwarzpulverblock",
    "blaze_rod_bundle": "Lohenrutenbündel",
    "leather_block": "Lederblock",
    "feather_block": "Federblock",
    "ender_pearl_block": "Enderperlenblock",
    "rotten_flesh_block": "Block aus verrottetem Fleisch",
    "carrot_crate": "Karottenkiste",
    "potato_crate": "Kartoffelkiste",
    "beetroot_crate": "Rote-Bete-Kiste",
    "apple_crate": "Apfelkiste",
}
FR_BLOCKS = {
    "flint_block": "Bloc de silex",
    "sugar_cane_bundle": "Botte de cannes à sucre",
    "charcoal_block": "Bloc de charbon de bois",
    "gunpowder_block": "Bloc de poudre à canon",
    "blaze_rod_bundle": "Fagot de bâtons de Blaze",
    "leather_block": "Bloc de cuir",
    "feather_block": "Bloc de plumes",
    "ender_pearl_block": "Bloc de perles de l'Ender",
    "rotten_flesh_block": "Bloc de chair putréfiée",
    "carrot_crate": "Caisse de carottes",
    "potato_crate": "Caisse de pommes de terre",
    "beetroot_crate": "Caisse de betteraves",
    "apple_crate": "Caisse de pommes",
}

# vanilla block, result item, count, recipe-book category folder, extra condition option
BACK = [
    ("quartz_block", "quartz", 4, None),
    ("amethyst_block", "amethyst_shard", 4, "balancing_changes"),
    ("clay", "clay_ball", 4, None),
    ("glowstone", "glowstone_dust", 4, None),
    ("snow_block", "snowball", 4, None),
    ("honeycomb_block", "honeycomb", 4, None),
    ("bricks", "brick", 4, None),
    ("nether_bricks", "nether_brick", 4, None),
    ("dripstone_block", "pointed_dripstone", 4, None),
    ("prismarine", "prismarine_shard", 4, None),
    ("prismarine_bricks", "prismarine_shard", 9, None),
    ("dark_prismarine", "prismarine_shard", 8, None),
    ("magma_block", "magma_cream", 4, "balancing_changes"),
    ("sandstone", "sand", 4, None),
    ("red_sandstone", "red_sand", 4, None),
    ("nether_wart_block", "nether_wart", 9, None),
]


def write(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)
        f.write("\n")


def advancement(recipe_id, item, conditions=None):
    adv = {
        "parent": "minecraft:recipes/root",
        "criteria": {
            "has_item": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"items": item}]}},
            "has_the_recipe": {"trigger": "minecraft:recipe_unlocked", "conditions": {"recipes": recipe_id}},
        },
        "requirements": [["has_the_recipe", "has_item"]],
        "rewards": {"recipes": [recipe_id]},
    }
    if conditions:
        adv = {"fabric:load_conditions": conditions, **adv}
    return adv


def main():
    for d in ("blockstates", "models", "items"):
        shutil.rmtree(f"{A}/{d}", ignore_errors=True)
    for d in ("recipe", "advancement", "loot_table"):
        shutil.rmtree(f"{D}/{d}", ignore_errors=True)

    en = {"itemGroup.storageback.storageback": "Storage & Back"}
    pl = {"itemGroup.storageback.storageback": "Storage & Back"}
    zh = {"itemGroup.storageback.storageback": "存储与还原"}
    de = {"itemGroup.storageback.storageback": "Storage & Back"}
    fr = {"itemGroup.storageback.storageback": "Storage & Back"}
    tools = {}
    storage_tag = []

    for bid, ing, kind, tool, en_name, pl_name in BLOCKS:
        full = f"{NS}:{bid}"
        en[f"block.{NS}.{bid}"] = en_name
        pl[f"block.{NS}.{bid}"] = pl_name
        zh[f"block.{NS}.{bid}"] = ZH_BLOCKS[bid]
        de[f"block.{NS}.{bid}"] = DE_BLOCKS[bid]
        fr[f"block.{NS}.{bid}"] = FR_BLOCKS[bid]
        tools.setdefault(tool, []).append(full)
        storage_tag.append(full)

        # blockstate + models
        if kind == "pillar":
            write(f"{A}/blockstates/{bid}.json", {"variants": {
                "axis=x": {"model": f"{NS}:block/{bid}_horizontal", "x": 90, "y": 90},
                "axis=y": {"model": f"{NS}:block/{bid}"},
                "axis=z": {"model": f"{NS}:block/{bid}_horizontal", "x": 90},
            }})
            tex = {"end": f"{NS}:block/{bid}_top", "side": f"{NS}:block/{bid}_side"}
            write(f"{A}/models/block/{bid}.json", {"parent": "minecraft:block/cube_column", "textures": tex})
            write(f"{A}/models/block/{bid}_horizontal.json", {"parent": "minecraft:block/cube_column_horizontal", "textures": tex})
        elif kind == "column":
            write(f"{A}/blockstates/{bid}.json", {"variants": {"": {"model": f"{NS}:block/{bid}"}}})
            write(f"{A}/models/block/{bid}.json", {"parent": "minecraft:block/cube_bottom_top", "textures": {
                "top": f"{NS}:block/{bid}_top", "side": f"{NS}:block/{bid}_side", "bottom": f"{NS}:block/crate_bottom"}})
        elif kind == "pearls":
            write(f"{A}/blockstates/{bid}.json", {"variants": {"": {"model": f"{NS}:block/{bid}"}}})
            # 9-sphere model + texture: tools/gen_pearl_model.py (must run after this rmtree)
        else:
            write(f"{A}/blockstates/{bid}.json", {"variants": {"": {"model": f"{NS}:block/{bid}"}}})
            write(f"{A}/models/block/{bid}.json", {"parent": "minecraft:block/cube_all", "textures": {"all": f"{NS}:block/{bid}"}})
        write(f"{A}/items/{bid}.json", {"model": {"type": "minecraft:model", "model": f"{NS}:block/{bid}"}})

        # loot table: drops itself (explosions may destroy it, like vanilla storage blocks)
        write(f"{D}/loot_table/blocks/{bid}.json", {
            "type": "minecraft:block",
            "pools": [{"rolls": 1.0, "bonus_rolls": 0.0,
                       "entries": [{"type": "minecraft:item", "name": full}],
                       "conditions": [{"condition": "minecraft:survives_explosion"}]}],
            "random_sequence": f"{NS}:blocks/{bid}",
        })

        # recipes: 9 items -> block (shaped 3x3), block -> 9 items
        write(f"{D}/recipe/{bid}.json", {
            "type": "minecraft:crafting_shaped", "category": "building",
            "key": {"#": f"minecraft:{ing}"}, "pattern": ["###", "###", "###"],
            "result": {"id": full},
        })
        unpack = f"{ing}_from_{bid}"
        write(f"{D}/recipe/{unpack}.json", {
            "type": "minecraft:crafting_shapeless", "category": "misc",
            "ingredients": [full], "result": {"id": f"minecraft:{ing}", "count": 9},
        })
        write(f"{D}/advancement/recipes/building_blocks/{bid}.json", advancement(f"{NS}:{bid}", f"minecraft:{ing}"))
        write(f"{D}/advancement/recipes/misc/{unpack}.json", advancement(f"{NS}:{unpack}", full))

    for block, item, count, extra in BACK:
        rid = f"{item}_from_{block}"
        conds = [{"condition": f"{NS}:config", "option": "back_recipes"}]
        if extra:
            conds.append({"condition": f"{NS}:config", "option": extra})
        write(f"{D}/recipe/{rid}.json", {
            "fabric:load_conditions": conds,
            "type": "minecraft:crafting_shapeless", "category": "misc",
            "ingredients": [f"minecraft:{block}"], "result": {"id": f"minecraft:{item}", "count": count},
        })
        write(f"{D}/advancement/recipes/misc/{rid}.json", advancement(f"{NS}:{rid}", f"minecraft:{block}", conds))

    # Guide book: shapeless Book + Flint Block. Lang keys are merged below.
    write(f"{A}/models/item/guide_book.json", {
        "parent": "minecraft:item/generated",
        "textures": {"layer0": f"{NS}:item/guide_book"},
    })
    write(f"{A}/items/guide_book.json", {"model": {"type": "minecraft:model", "model": f"{NS}:item/guide_book"}})
    write(f"{D}/recipe/guide_book.json", {
        "type": "minecraft:crafting_shapeless", "category": "misc",
        "ingredients": ["minecraft:book", f"{NS}:flint_block"],
        "result": {"id": f"{NS}:guide_book"},
    })
    write(f"{D}/advancement/recipes/misc/guide_book.json", advancement(f"{NS}:guide_book", f"{NS}:flint_block"))

    # tags
    mc = f"{RES}/data/minecraft/tags/block"
    for tool, ids in tools.items():
        write(f"{mc}/mineable/{tool}.json", {"replace": False, "values": ids})
    c_block = f"{RES}/data/c/tags/block"
    c_item = f"{RES}/data/c/tags/item"
    for base in (c_block, c_item):
        shutil.rmtree(f"{base}/storage_blocks", ignore_errors=True)
        write(f"{base}/storage_blocks.json", {"replace": False, "values": [f"#c:storage_blocks/{b[1]}" for b in BLOCKS]})
        for bid, ing, *_ in BLOCKS:
            write(f"{base}/storage_blocks/{ing}.json", {"replace": False, "values": [f"{NS}:{bid}"]})

    # fuel: 9 blaze rods (9 x 2400 ticks); charcoal block reuses minecraft:cooking/time_coal_block
    write(f"{D}/context_int_provider/cooking/time_blaze_rod_bundle.json", {
        "type": "minecraft:div", "left": 21600,
        "right": {"type": "minecraft:conditional", "condition": "minecraft:block/fast_cooking",
                  "on_false": "minecraft:cooking/normal_burn_time_reduction_factor",
                  "on_true": "minecraft:cooking/fast_burn_time_reduction_factor"},
    })

    en.update({
        "config.storageback.title": "Storage & Back",
        "config.storageback.category.recipes": "Recipes",
        "config.storageback.balancing_changes": "Balancing changes",
        "config.storageback.balancing_changes.tooltip": "Recipes that change vanilla balance: Amethyst Block → 4 Amethyst Shards and Magma Block → 4 Magma Cream.",
        "config.storageback.back_recipes": "Back recipes",
        "config.storageback.back_recipes.tooltip": "All recipes that turn vanilla blocks back into their items (Quartz Block → 4 Nether Quartz, Bricks → 4 Bricks, ...).",
        "config.storageback.reload_note": "Recipes are server data: applies after /reload or rejoining the world. On a server, edit config/storageback.json there.",
        "modmenu.descriptionTranslation.storageback": "Storage blocks for flint, sugar cane, charcoal, gunpowder, blaze rods, leather, feathers, ender pearls, rotten flesh and crops, plus recipes that turn vanilla blocks back into their items.",
    })
    pl.update({
        "config.storageback.title": "Storage & Back",
        "config.storageback.category.recipes": "Receptury",
        "config.storageback.balancing_changes": "Zmiany balansu",
        "config.storageback.balancing_changes.tooltip": "Receptury zmieniające balans gry: Blok ametystu → 4 odłamki ametystu i Blok magmy → 4 kremy magmowe.",
        "config.storageback.back_recipes": "Receptury odwrotne",
        "config.storageback.back_recipes.tooltip": "Wszystkie receptury zamieniające bloki z gry z powrotem w przedmioty (Blok kwarcu → 4 kwarce z Netheru, Cegły → 4 cegły, ...).",
        "config.storageback.reload_note": "Receptury to dane serwera: zmiana działa po /reload lub ponownym wejściu do świata. Na serwerze edytuj tam plik config/storageback.json.",
        "modmenu.descriptionTranslation.storageback": "Bloki do przechowywania krzemienia, trzciny cukrowej, węgla drzewnego, prochu, płomiennych różdżek, skóry, piór, pereł Kresu, zgniłego mięsa i warzyw oraz receptury zamieniające bloki z gry z powrotem w przedmioty.",
    })
    zh.update({
        "config.storageback.title": "存储与还原",
        "config.storageback.category.recipes": "配方",
        "config.storageback.balancing_changes": "平衡性调整",
        "config.storageback.balancing_changes.tooltip": "会改变原版平衡的配方：紫水晶块 → 4个紫水晶碎片，以及岩浆块 → 4个岩浆膏。",
        "config.storageback.back_recipes": "还原配方",
        "config.storageback.back_recipes.tooltip": "所有将原版方块还原为对应物品的配方（石英块 → 4个下界石英，红砖块 → 4个红砖，……）。",
        "config.storageback.reload_note": "配方属于服务器数据：执行 /reload 或重新进入世界后生效。在服务器上请编辑该服务器的 config/storageback.json。",
        "modmenu.descriptionTranslation.storageback": "为燧石、甘蔗、木炭、火药、烈焰棒、皮革、羽毛、末影珍珠、腐肉和农作物提供存储方块，并加入将原版方块还原为对应物品的配方。",
    })
    de.update({
        "config.storageback.title": "Storage & Back",
        "config.storageback.category.recipes": "Rezepte",
        "config.storageback.balancing_changes": "Balanceänderungen",
        "config.storageback.balancing_changes.tooltip": "Rezepte, die die Vanilla-Balance ändern: Amethystblock → 4 Amethystscherben und Magmablock → 4 Magmacreme.",
        "config.storageback.back_recipes": "Rückrezepte",
        "config.storageback.back_recipes.tooltip": "Alle Rezepte, die Vanilla-Blöcke wieder in ihre Gegenstände verwandeln (Quarzblock → 4 Netherquarz, Ziegelsteine → 4 Ziegel, ...).",
        "config.storageback.reload_note": "Rezepte sind Serverdaten: gilt nach /reload oder erneutem Betreten der Welt. Auf einem Server dort config/storageback.json bearbeiten.",
        "modmenu.descriptionTranslation.storageback": "Lagerblöcke für Feuerstein, Zuckerrohr, Holzkohle, Schwarzpulver, Lohenruten, Leder, Federn, Enderperlen, verrottetes Fleisch und Feldfrüchte sowie Rezepte, die Vanilla-Blöcke wieder in ihre Gegenstände verwandeln.",
    })
    fr.update({
        "config.storageback.title": "Storage & Back",
        "config.storageback.category.recipes": "Recettes",
        "config.storageback.balancing_changes": "Changements d'équilibrage",
        "config.storageback.balancing_changes.tooltip": "Recettes qui modifient l'équilibrage vanilla : Bloc d'améthyste → 4 éclats d'améthyste et Bloc de magma → 4 crèmes de magma.",
        "config.storageback.back_recipes": "Recettes inverses",
        "config.storageback.back_recipes.tooltip": "Toutes les recettes qui reconvertissent les blocs vanilla en leurs objets (Bloc de quartz → 4 quartz du Nether, Briques → 4 briques, ...).",
        "config.storageback.reload_note": "Les recettes sont des données du serveur : s'applique après /reload ou en rejoignant le monde. Sur un serveur, modifiez-y config/storageback.json.",
        "modmenu.descriptionTranslation.storageback": "Blocs de stockage pour le silex, la canne à sucre, le charbon de bois, la poudre à canon, les bâtons de Blaze, le cuir, les plumes, les perles de l'Ender, la chair putréfiée et les cultures, plus des recettes qui reconvertissent les blocs vanilla en leurs objets.",
    })
    en.update({
        "item.storageback.guide_book": "Storage & Back Guide",
        "item.storageback.guide_book.desc": "A guide to the new blocks and recipes",
        "book.storageback.title_heading": "Storage & Back",
        "book.storageback.intro": "The new storage blocks, the back recipes, and the config toggles.",
        "book.storageback.heading.index": "Contents",
        "book.storageback.heading.back": "Back recipes",
        "book.storageback.heading.config": "Config",
        "book.storageback.heading.crafting": "Crafting",
        "book.storageback.heading.uncrafting": "Uncrafting",
        "book.storageback.heading.shapeless": "Shapeless",
        "book.storageback.category.storage": "Storage blocks",
        "book.storageback.category.back": "Back recipes",
        "book.storageback.category.config": "Config",
        "book.storageback.disabled": "Currently disabled in the config.",
        "book.storageback.balancing": "Balancing recipe",
        "book.storageback.see_also": "See also:",
        "book.storageback.link.guide_recipe": "Guide book recipe",
        "book.storageback.nav.index": "Contents",
        "book.storageback.nav.back": "Back",
        "book.storageback.status.on": "Currently enabled.",
        "book.storageback.status.off": "Currently disabled.",
        "book.storageback.page.flint_block": "A stone-like block. Needs a pickaxe to mine.\n\nUsed with a Book to craft this guide.",
        "book.storageback.page.sugar_cane_bundle": "Rotates like a log.\nBurns. Compostable.",
        "book.storageback.page.charcoal_block": "Furnace fuel: smelts 80 items, the same as a Block of Coal.\nBurns.",
        "book.storageback.page.gunpowder_block": "Falls like sand.\nDoes not explode.",
        "book.storageback.page.blaze_rod_bundle": "Rotates like a log.\nGives off a little light (level 5).\nFurnace fuel: smelts 108 items.",
        "book.storageback.page.leather_block": "A soft, wool-like block with stitching.\nBurns.",
        "book.storageback.page.feather_block": "Landing on it deals only 20% fall damage, like a Hay Bale.\nBurns.",
        "book.storageback.page.ender_pearl_block": "A cluster of 9 touching pearls (8 at the corners, 1 in the centre) that you can see between.\n\nEnder Pearls only stack to 16; this stores 9 per slot.",
        "book.storageback.page.rotten_flesh_block": "Handy storage for mob farms.\nCompostable.",
        "book.storageback.page.carrot_crate": "A wooden crate. Mine it with an axe.\nBurns. Compostable.",
        "book.storageback.page.potato_crate": "A wooden crate. Mine it with an axe.\nBurns. Compostable.",
        "book.storageback.page.beetroot_crate": "A wooden crate. Mine it with an axe.\nBurns. Compostable.",
        "book.storageback.page.apple_crate": "A wooden crate. Mine it with an axe.\nBurns. Compostable.",
        "book.storageback.page.back.intro": "Recipes marked * can be disabled.",
        "book.storageback.page.back.quartz": "Gives 4 Nether Quartz.",
        "book.storageback.page.back.amethyst": "Gives 4 Amethyst Shards.\n\nThis is a balancing recipe and can be turned off in the config.",
        "book.storageback.page.back.clay": "Gives 4 Clay Balls.",
        "book.storageback.page.back.glowstone": "Gives 4 Glowstone Dust.",
        "book.storageback.page.back.snow": "Gives 4 Snowballs.",
        "book.storageback.page.back.honeycomb": "Gives 4 Honeycomb.",
        "book.storageback.page.back.bricks": "Gives 4 Bricks.",
        "book.storageback.page.back.nether_bricks": "Gives 4 Nether Bricks.",
        "book.storageback.page.back.dripstone": "Gives 4 Pointed Dripstone.",
        "book.storageback.page.back.prismarine": "Gives 4 Prismarine Shards.",
        "book.storageback.page.back.prismarine_bricks": "Gives 9 Prismarine Shards.",
        "book.storageback.page.back.dark_prismarine": "Gives 8 Prismarine Shards. The black dye is lost.",
        "book.storageback.page.back.magma": "Gives 4 Magma Cream.\n\nThis is a balancing recipe and can be turned off in the config.",
        "book.storageback.page.back.sandstone": "Gives 4 Sand.",
        "book.storageback.page.back.red_sandstone": "Gives 4 Red Sand.",
        "book.storageback.page.back.nether_wart": "Gives 9 Nether Wart.",
        "book.storageback.page.config.balancing": "Balancing changes (on by default): Amethyst Block → 4 Amethyst Shards, and Magma Block → 4 Magma Cream. Turn this off to remove only those two.",
        "book.storageback.page.config.back": "On by default. Every recipe that turns a vanilla block back into its items, including the two balancing ones.",
        "book.storageback.page.config.how": "Edit storageback.json in config or Mod Menu, then /reload.",
    })
    pl.update({
        "item.storageback.guide_book": "Przewodnik Storage & Back",
        "item.storageback.guide_book.desc": "Przewodnik po nowych blokach i recepturach",
        "book.storageback.title_heading": "Storage & Back",
        "book.storageback.intro": "Nowe bloki magazynowe, receptury odwrotne i ustawienia.",
        "book.storageback.heading.index": "Spis treści",
        "book.storageback.heading.back": "Receptury odwrotne",
        "book.storageback.heading.config": "Ustawienia",
        "book.storageback.heading.crafting": "Wytwarzanie",
        "book.storageback.heading.uncrafting": "Rozbieranie",
        "book.storageback.heading.shapeless": "Bez układu",
        "book.storageback.category.storage": "Bloki magazynowe",
        "book.storageback.category.back": "Receptury odwrotne",
        "book.storageback.category.config": "Ustawienia",
        "book.storageback.disabled": "Obecnie wyłączone w ustawieniach.",
        "book.storageback.balancing": "Receptura balansująca",
        "book.storageback.see_also": "Zobacz też:",
        "book.storageback.link.guide_recipe": "Receptura przewodnika",
        "book.storageback.nav.index": "Spis treści",
        "book.storageback.nav.back": "Wstecz",
        "book.storageback.status.on": "Obecnie włączone.",
        "book.storageback.status.off": "Obecnie wyłączone.",
        "book.storageback.page.flint_block": "Kamienny blok. Do wykopania potrzebny jest kilof. Z książką służy do wytworzenia tego przewodnika.",
        "book.storageback.page.sugar_cane_bundle": "Obraca się jak kłoda.\nPali się. Nadaje się do kompostownika.",
        "book.storageback.page.charcoal_block": "Paliwo do pieca: wystarcza na 80 przedmiotów, tak jak Blok węgla.\nPali się.",
        "book.storageback.page.gunpowder_block": "Spada jak piasek.\nNie wybucha.",
        "book.storageback.page.blaze_rod_bundle": "Ustawia się jak kłoda. Słabo świeci (poziom 5).\nPaliwo: wystarcza na 108 przedmiotów.",
        "book.storageback.page.leather_block": "Miękki blok, jak wełna, ze szwem.\nPali się.",
        "book.storageback.page.feather_block": "Lądowanie na nim zadaje tylko 20% obrażeń od upadku, jak snop siana.\nPali się.",
        "book.storageback.page.ender_pearl_block": "To 9 stykających się pereł (8 w rogach, 1 w środku). Widać między nimi.\n\nEnderperła układa się tylko do 16 sztuk; blok mieści 9.",
        "book.storageback.page.rotten_flesh_block": "Przydatny do łupu z farm potworów.\nNadaje się do kompostownika.",
        "book.storageback.page.carrot_crate": "Drewniana skrzynka. Wykop ją siekierą.\nPali się. Nadaje się do kompostownika.",
        "book.storageback.page.potato_crate": "Drewniana skrzynka. Wykop ją siekierą.\nPali się. Nadaje się do kompostownika.",
        "book.storageback.page.beetroot_crate": "Drewniana skrzynka. Wykop ją siekierą.\nPali się. Nadaje się do kompostownika.",
        "book.storageback.page.apple_crate": "Drewniana skrzynka. Wykop ją siekierą.\nPali się. Nadaje się do kompostownika.",
        "book.storageback.page.back.intro": "Receptury z * można wyłączyć.",
        "book.storageback.page.back.quartz": "Daje 4 netherowe kwarce.",
        "book.storageback.page.back.amethyst": "Daje 4 odłamki ametystu.\n\nTo receptura balansująca; można ją wyłączyć w ustawieniach.",
        "book.storageback.page.back.clay": "Daje 4 kulki gliny.",
        "book.storageback.page.back.glowstone": "Daje 4 jasnopyły.",
        "book.storageback.page.back.snow": "Daje 4 śnieżki.",
        "book.storageback.page.back.honeycomb": "Daje 4 plastry miodu.",
        "book.storageback.page.back.bricks": "Daje 4 cegły.",
        "book.storageback.page.back.nether_bricks": "Daje 4 netherowe cegły.",
        "book.storageback.page.back.dripstone": "Daje 4 spiczaste nacieki.",
        "book.storageback.page.back.prismarine": "Daje 4 odłamki pryzmarynu.",
        "book.storageback.page.back.prismarine_bricks": "Daje 9 odłamków pryzmarynu.",
        "book.storageback.page.back.dark_prismarine": "Daje 8 odłamków pryzmarynu. Czarny barwnik przepada.",
        "book.storageback.page.back.magma": "Daje 4 magmowe kremy.\n\nTo receptura balansująca; można ją wyłączyć w ustawieniach.",
        "book.storageback.page.back.sandstone": "Daje 4 piasek.",
        "book.storageback.page.back.red_sandstone": "Daje 4 czerwony piasek.",
        "book.storageback.page.back.nether_wart": "Daje 9 brodawek netherowych.",
        "book.storageback.page.config.balancing": "Zmiany balansu (domyślnie włączone): Blok ametystu → 4 odłamki ametystu i Blok magmy → 4 magmowe kremy. Wyłączenie usuwa tylko te dwie.",
        "book.storageback.page.config.back": "Domyślnie włączone. Wszystkie receptury zamieniające blok z gry z powrotem w przedmioty, w tym obie balansujące.",
        "book.storageback.page.config.how": "Edytuj storageback.json w config albo Mod Menu, potem /reload.",
    })
    zh.update({
        "item.storageback.guide_book": "存储与还原指南",
        "item.storageback.guide_book.desc": "介绍新方块与配方的指南",
        "book.storageback.title_heading": "存储与还原",
        "book.storageback.intro": "新的存储方块、还原配方，以及配置开关。",
        "book.storageback.heading.index": "目录",
        "book.storageback.heading.back": "还原配方",
        "book.storageback.heading.config": "配置",
        "book.storageback.heading.crafting": "合成",
        "book.storageback.heading.uncrafting": "拆解",
        "book.storageback.heading.shapeless": "无序合成",
        "book.storageback.category.storage": "存储方块",
        "book.storageback.category.back": "还原配方",
        "book.storageback.category.config": "配置",
        "book.storageback.disabled": "当前已在配置中禁用。",
        "book.storageback.balancing": "平衡性配方",
        "book.storageback.see_also": "另见：",
        "book.storageback.link.guide_recipe": "指南合成配方",
        "book.storageback.nav.index": "目录",
        "book.storageback.nav.back": "返回",
        "book.storageback.status.on": "当前已启用。",
        "book.storageback.status.off": "当前已禁用。",
        "book.storageback.page.flint_block": "类似石头的方块，需要用镐开采。\n\n可与书一起合成这本指南。",
        "book.storageback.page.sugar_cane_bundle": "可像原木一样调整朝向。\n可燃，可堆肥。",
        "book.storageback.page.charcoal_block": "熔炉燃料：可烧炼80个物品，与煤炭块相同。\n可燃。",
        "book.storageback.page.gunpowder_block": "像沙子一样下落。\n不会爆炸。",
        "book.storageback.page.blaze_rod_bundle": "可像原木一样调整朝向。\n会发出微光（亮度5）。\n熔炉燃料：可烧炼108个物品。",
        "book.storageback.page.leather_block": "柔软如羊毛、带有缝线的方块。\n可燃。",
        "book.storageback.page.feather_block": "落在上面只承受20%摔落伤害，与干草捆相同。\n可燃。",
        "book.storageback.page.ender_pearl_block": "由9颗紧贴的末影珍珠组成（四角8颗，中心1颗），可以从缝隙中看过去。\n\n末影珍珠最多堆叠16个；此方块每个槽位可存放9个。",
        "book.storageback.page.rotten_flesh_block": "方便存放刷怪塔的掉落物。\n可堆肥。",
        "book.storageback.page.carrot_crate": "木箱，用斧开采。\n可燃，可堆肥。",
        "book.storageback.page.potato_crate": "木箱，用斧开采。\n可燃，可堆肥。",
        "book.storageback.page.beetroot_crate": "木箱，用斧开采。\n可燃，可堆肥。",
        "book.storageback.page.apple_crate": "木箱，用斧开采。\n可燃，可堆肥。",
        "book.storageback.page.back.intro": "标有 * 的配方可以关闭。",
        "book.storageback.page.back.quartz": "获得4个下界石英。",
        "book.storageback.page.back.amethyst": "获得4个紫水晶碎片。\n\n这是平衡性配方，可在配置中关闭。",
        "book.storageback.page.back.clay": "获得4个黏土球。",
        "book.storageback.page.back.glowstone": "获得4个荧石粉。",
        "book.storageback.page.back.snow": "获得4个雪球。",
        "book.storageback.page.back.honeycomb": "获得4个蜜脾。",
        "book.storageback.page.back.bricks": "获得4个红砖。",
        "book.storageback.page.back.nether_bricks": "获得4个下界砖。",
        "book.storageback.page.back.dripstone": "获得4个滴水石锥。",
        "book.storageback.page.back.prismarine": "获得4个海晶碎片。",
        "book.storageback.page.back.prismarine_bricks": "获得9个海晶碎片。",
        "book.storageback.page.back.dark_prismarine": "获得8个海晶碎片。黑色染料会损失。",
        "book.storageback.page.back.magma": "获得4个岩浆膏。\n\n这是平衡性配方，可在配置中关闭。",
        "book.storageback.page.back.sandstone": "获得4个沙子。",
        "book.storageback.page.back.red_sandstone": "获得4个红沙。",
        "book.storageback.page.back.nether_wart": "获得9个下界疣。",
        "book.storageback.page.config.balancing": "平衡性调整（默认开启）：紫水晶块 → 4个紫水晶碎片，岩浆块 → 4个岩浆膏。关闭后只会移除这两项。",
        "book.storageback.page.config.back": "默认开启。所有将原版方块还原为对应物品的配方，包括两项平衡性配方。",
        "book.storageback.page.config.how": "在 config 中编辑 storageback.json，或使用 Mod Menu，然后执行 /reload。",
    })
    de.update({
        "item.storageback.guide_book": "Storage-&-Back-Anleitung",
        "item.storageback.guide_book.desc": "Eine Anleitung zu den neuen Blöcken und Rezepten",
        "book.storageback.title_heading": "Storage & Back",
        "book.storageback.intro": "Die neuen Lagerblöcke, die Rückrezepte und die Einstellungen.",
        "book.storageback.heading.index": "Inhalt",
        "book.storageback.heading.back": "Rückrezepte",
        "book.storageback.heading.config": "Einstellungen",
        "book.storageback.heading.crafting": "Herstellung",
        "book.storageback.heading.uncrafting": "Zerlegen",
        "book.storageback.heading.shapeless": "Formlos",
        "book.storageback.category.storage": "Lagerblöcke",
        "book.storageback.category.back": "Rückrezepte",
        "book.storageback.category.config": "Einstellungen",
        "book.storageback.disabled": "Derzeit in den Einstellungen deaktiviert.",
        "book.storageback.balancing": "Balance-Rezept",
        "book.storageback.see_also": "Siehe auch:",
        "book.storageback.link.guide_recipe": "Anleitungsrezept",
        "book.storageback.nav.index": "Inhalt",
        "book.storageback.nav.back": "Zurück",
        "book.storageback.status.on": "Derzeit aktiviert.",
        "book.storageback.status.off": "Derzeit deaktiviert.",
        "book.storageback.page.flint_block": "Ein steinähnlicher Block. Zum Abbauen wird eine Spitzhacke benötigt.\n\nZusammen mit einem Buch wird diese Anleitung hergestellt.",
        "book.storageback.page.sugar_cane_bundle": "Lässt sich wie ein Stamm drehen.\nBrennbar. Kompostierbar.",
        "book.storageback.page.charcoal_block": "Ofenbrennstoff: schmilzt 80 Gegenstände, genau wie ein Kohleblock.\nBrennbar.",
        "book.storageback.page.gunpowder_block": "Fällt wie Sand.\nExplodiert nicht.",
        "book.storageback.page.blaze_rod_bundle": "Lässt sich wie ein Stamm drehen.\nGibt etwas Licht ab (Stufe 5).\nOfenbrennstoff: schmilzt 108 Gegenstände.",
        "book.storageback.page.leather_block": "Ein weicher, wollähnlicher Block mit Nähten.\nBrennbar.",
        "book.storageback.page.feather_block": "Landen darauf verursacht nur 20 % Fallschaden, wie bei einem Strohballen.\nBrennbar.",
        "book.storageback.page.ender_pearl_block": "Ein Haufen aus 9 sich berührenden Perlen (8 an den Ecken, 1 in der Mitte), zwischen denen man hindurchsehen kann.\n\nEnderperlen stapeln sich nur bis 16; dieser Block lagert 9 pro Platz.",
        "book.storageback.page.rotten_flesh_block": "Praktischer Lagerblock für Monsterfarmen.\nKompostierbar.",
        "book.storageback.page.carrot_crate": "Eine Holzkiste. Mit einer Axt abbauen.\nBrennbar. Kompostierbar.",
        "book.storageback.page.potato_crate": "Eine Holzkiste. Mit einer Axt abbauen.\nBrennbar. Kompostierbar.",
        "book.storageback.page.beetroot_crate": "Eine Holzkiste. Mit einer Axt abbauen.\nBrennbar. Kompostierbar.",
        "book.storageback.page.apple_crate": "Eine Holzkiste. Mit einer Axt abbauen.\nBrennbar. Kompostierbar.",
        "book.storageback.page.back.intro": "Mit * markierte Rezepte können deaktiviert werden.",
        "book.storageback.page.back.quartz": "Gibt 4 Netherquarz.",
        "book.storageback.page.back.amethyst": "Gibt 4 Amethystscherben.\n\nDies ist ein Balance-Rezept und kann in den Einstellungen ausgeschaltet werden.",
        "book.storageback.page.back.clay": "Gibt 4 Tonklumpen.",
        "book.storageback.page.back.glowstone": "Gibt 4 Leuchtsteinstaub.",
        "book.storageback.page.back.snow": "Gibt 4 Schneebälle.",
        "book.storageback.page.back.honeycomb": "Gibt 4 Honigwaben.",
        "book.storageback.page.back.bricks": "Gibt 4 Ziegel.",
        "book.storageback.page.back.nether_bricks": "Gibt 4 Netherziegel.",
        "book.storageback.page.back.dripstone": "Gibt 4 Spitze Tropfsteine.",
        "book.storageback.page.back.prismarine": "Gibt 4 Prismarinscherben.",
        "book.storageback.page.back.prismarine_bricks": "Gibt 9 Prismarinscherben.",
        "book.storageback.page.back.dark_prismarine": "Gibt 8 Prismarinscherben. Der schwarze Farbstoff geht verloren.",
        "book.storageback.page.back.magma": "Gibt 4 Magmacreme.\n\nDies ist ein Balance-Rezept und kann in den Einstellungen ausgeschaltet werden.",
        "book.storageback.page.back.sandstone": "Gibt 4 Sand.",
        "book.storageback.page.back.red_sandstone": "Gibt 4 Roten Sand.",
        "book.storageback.page.back.nether_wart": "Gibt 9 Netherwarzen.",
        "book.storageback.page.config.balancing": "Balanceänderungen (standardmäßig an): Amethystblock → 4 Amethystscherben und Magmablock → 4 Magmacreme. Ausschalten entfernt nur diese beiden.",
        "book.storageback.page.config.back": "Standardmäßig an. Jedes Rezept, das einen Vanilla-Block wieder in seine Gegenstände verwandelt, einschließlich der beiden Balance-Rezepte.",
        "book.storageback.page.config.how": "storageback.json in config oder Mod Menu bearbeiten, dann /reload.",
    })
    fr.update({
        "item.storageback.guide_book": "Guide Storage & Back",
        "item.storageback.guide_book.desc": "Un guide des nouveaux blocs et recettes",
        "book.storageback.title_heading": "Storage & Back",
        "book.storageback.intro": "Les nouveaux blocs de stockage, les recettes inverses et les options.",
        "book.storageback.heading.index": "Sommaire",
        "book.storageback.heading.back": "Recettes inverses",
        "book.storageback.heading.config": "Configuration",
        "book.storageback.heading.crafting": "Fabrication",
        "book.storageback.heading.uncrafting": "Défabrication",
        "book.storageback.heading.shapeless": "Sans forme",
        "book.storageback.category.storage": "Blocs de stockage",
        "book.storageback.category.back": "Recettes inverses",
        "book.storageback.category.config": "Configuration",
        "book.storageback.disabled": "Actuellement désactivé dans la configuration.",
        "book.storageback.balancing": "Recette d'équilibrage",
        "book.storageback.see_also": "Voir aussi :",
        "book.storageback.link.guide_recipe": "Recette du guide",
        "book.storageback.nav.index": "Sommaire",
        "book.storageback.nav.back": "Retour",
        "book.storageback.status.on": "Actuellement activé.",
        "book.storageback.status.off": "Actuellement désactivé.",
        "book.storageback.page.flint_block": "Un bloc semblable à de la pierre. Il faut une pioche pour le miner.\n\nUtilisé avec un livre pour fabriquer ce guide.",
        "book.storageback.page.sugar_cane_bundle": "S'oriente comme une bûche.\nInflammable. Compostable.",
        "book.storageback.page.charcoal_block": "Combustible de fourneau : cuit 80 objets, comme un bloc de charbon.\nInflammable.",
        "book.storageback.page.gunpowder_block": "Tombe comme le sable.\nN'explose pas.",
        "book.storageback.page.blaze_rod_bundle": "S'oriente comme une bûche.\nÉmet un peu de lumière (niveau 5).\nCombustible de fourneau : cuit 108 objets.",
        "book.storageback.page.leather_block": "Un bloc souple, semblable à de la laine, avec des coutures.\nInflammable.",
        "book.storageback.page.feather_block": "Atterrir dessus n'inflige que 20 % des dégâts de chute, comme une botte de paille.\nInflammable.",
        "book.storageback.page.ender_pearl_block": "Un amas de 9 perles qui se touchent (8 aux coins, 1 au centre) et entre lesquelles on peut voir.\n\nLes perles de l'Ender ne s'empilent que jusqu'à 16 ; ce bloc en stocke 9 par emplacement.",
        "book.storageback.page.rotten_flesh_block": "Stockage pratique pour les fermes à créatures.\nCompostable.",
        "book.storageback.page.carrot_crate": "Une caisse en bois. Minez-la avec une hache.\nInflammable. Compostable.",
        "book.storageback.page.potato_crate": "Une caisse en bois. Minez-la avec une hache.\nInflammable. Compostable.",
        "book.storageback.page.beetroot_crate": "Une caisse en bois. Minez-la avec une hache.\nInflammable. Compostable.",
        "book.storageback.page.apple_crate": "Une caisse en bois. Minez-la avec une hache.\nInflammable. Compostable.",
        "book.storageback.page.back.intro": "Les recettes marquées * peuvent être désactivées.",
        "book.storageback.page.back.quartz": "Donne 4 quartz du Nether.",
        "book.storageback.page.back.amethyst": "Donne 4 éclats d'améthyste.\n\nC'est une recette d'équilibrage, désactivable dans la configuration.",
        "book.storageback.page.back.clay": "Donne 4 mottes d'argile.",
        "book.storageback.page.back.glowstone": "Donne 4 poudres lumineuses.",
        "book.storageback.page.back.snow": "Donne 4 boules de neige.",
        "book.storageback.page.back.honeycomb": "Donne 4 rayons de miel.",
        "book.storageback.page.back.bricks": "Donne 4 briques.",
        "book.storageback.page.back.nether_bricks": "Donne 4 briques du Nether.",
        "book.storageback.page.back.dripstone": "Donne 4 spéléothèmes pointus.",
        "book.storageback.page.back.prismarine": "Donne 4 éclats de prismarine.",
        "book.storageback.page.back.prismarine_bricks": "Donne 9 éclats de prismarine.",
        "book.storageback.page.back.dark_prismarine": "Donne 8 éclats de prismarine. La teinture noire est perdue.",
        "book.storageback.page.back.magma": "Donne 4 crèmes de magma.\n\nC'est une recette d'équilibrage, désactivable dans la configuration.",
        "book.storageback.page.back.sandstone": "Donne 4 sable.",
        "book.storageback.page.back.red_sandstone": "Donne 4 sable rouge.",
        "book.storageback.page.back.nether_wart": "Donne 9 verrues du Nether.",
        "book.storageback.page.config.balancing": "Changements d'équilibrage (activés par défaut) : Bloc d'améthyste → 4 éclats d'améthyste et Bloc de magma → 4 crèmes de magma. Les désactiver retire seulement ces deux recettes.",
        "book.storageback.page.config.back": "Activé par défaut. Chaque recette qui reconvertit un bloc vanilla en ses objets, y compris les deux recettes d'équilibrage.",
        "book.storageback.page.config.how": "Modifiez storageback.json dans config ou via Mod Menu, puis /reload.",
    })

    # Custom 3D model for the Ender Pearl Block (deleted by the models rmtree above).
    import importlib.util, pathlib
    pearl_path = pathlib.Path(__file__).with_name("gen_pearl_model.py")
    spec = importlib.util.spec_from_file_location("gen_pearl_model", pearl_path)
    pearl = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pearl)
    pearl.write_model()
    pearl.write_texture()

    write(f"{A}/lang/en_us.json", en)
    write(f"{A}/lang/pl_pl.json", pl)
    write(f"{A}/lang/zh_cn.json", zh)
    write(f"{A}/lang/de_de.json", de)
    write(f"{A}/lang/fr_fr.json", fr)


if __name__ == "__main__":
    main()
