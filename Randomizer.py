import random

champions = [

    "Aatrox", "Ahri", "Akali", "Akshan", "Alistar", "Amumu", "Anivia", "Annie", "Aphelios", "Ashe", "Aurelion Sol", "Azir", "Bard", "Bel'Veth", "Blitzcrank", "Brand", "Braum", "Briar", "Caitlyn", "Camille", "Cassiopeia", "Cho'Gath", "Corki", "Darius", "Diana", "Dr. Mundo", "Draven", "Ekko", "Elise", "Evelynn", "Ezreal", "Fiddlesticks", "Fiora", "Fizz", "Galio", "Gangplank", "Garen", "Gnar", "Gragas", "Graves", "Gwen", "Hecarim", "Heimerdinger", "Hwei", "Illaoi", "Irelia", "Ivern", "Janna", "Jarvan IV", "Jax", "Jayce", "Jhin", "Jinx", "K'Sante", "Kai'Sa", "Kalista", "Karma", "Karthus", "Kassadin", "Katarina", "Kayle", "Kayn", "Kennen", "Kha'Zix", "Kindred", "Kled", "Kog'Maw", "LeBlanc", "Lee Sin", "Leona", "Lillia", "Lissandra", "Lucian", "Lulu", "Lux", "Malphite", "Malzahar", "Maokai", "Master Yi", "Milio", "Miss Fortune", "Mordekaiser", "Morgana", "Naafiri", "Nami", "Nasus", "Nautilus", "Neeko", "Nidalee", "Nilah", "Nocturne", "Nunu & Willump", "Olaf", "Orianna", "Ornn", "Pantheon", "Poppy", "Pyke", "Qiyana", "Quinn", "Rakan", "Rammus", "Rek'Sai", "Rell", "Renata Glasc", "Renekton", "Rengar", "Riven", "Rumble", "Ryze", "Samira", "Sejuani", "Senna", "Seraphine", "Sett", "Shaco", "Shen", "Shyvana", "Singed", "Sion", "Sivir", "Skarner", "Smolder", "Sona", "Soraka", "Swain", "Sylas", "Syndra", "Tahm Kench", "Taliyah", "Talon", "Taric", "Teemo", "Thresh", "Tristana", "Trundle", "Tryndamere", "Twisted Fate", "Twitch", "Udyr", "Urgot", "Varus", "Vayne", "Veigar", "Vel'Koz", "Vex", "Vi", "Viego", "Viktor", "Vladimir", "Volibear", "Warwick", "Wukong", "Xayah", "Xerath", "Xin Zhao", "Yasuo", "Yone", "Yorick", "Yunara", "Yuumi", "Zac", "Zaahen", "Zed", "Zeri", "Ziggs", "Zilean", "Zoe", "Zyra"
    
    ]

rune_trees = [
    "Precision", "Domination", "Sorcery", "Resolve", "Inspiration"
]

precision = [
    "Press the Attack", "Lethal Tempo", "Fleet Footwork", "Conqueror"
]
precision_slot_1 = [
    "Absorb Life", "Triumph", "Presendce of Mind"
]
precision_slot_2 = [
    "Legend: Alacrity", "Legend: Haste", "Legend: Bloodline"
]
precision_slot_3 = [
    "Coup de Grace", "Cut Down", "Last Stand"
]

domination = [
    "Electrocute", "Dark Harvest", "Hail of Blades"
]
domination_slot_1 = [
    "Cheap Shot", "Taste of Blood", "Sudden Impact"
]
domination_slot_2 = [
    "Sixth Sense", "Grisly Mementos", "Deep Ward"
]
domination_slot_3 = [
    "Treasure Hunter", "Relentless Hunter", "Ultimate Hunter"
]

sorcery = [
    "Summon Aery", "Arcane Comet", "Phase Rush"
]
sorcery_slot_1 = [
    "Axiom Arcanist", "Manaflow Band", "Nimbus Cloak"
]
sorcery_slot_2 = [
    "Transcendence", "Celerity", "Absolute Focus"
]
sorcery_slot_3 = [
    "Scorch", "Waterwalking", "Gathering Storm"
]

resolve = [
    "Grasp of the Undying", "Aftershock", "Guardian"
]
resolve_slot_1 = [
    "Demolish", "Font of Life", "Shield Bash"
]
resolve_slot_2 = [
    "Conditioning", "Second Wind", "Bone Plating"
]
resolve_slot_3 = [
    "Overgrowth", "Revitalize", "Unflinching"
]

inspiration = [
    "Glacial Augment", "Unsealed Spellbook", "First Strike"
]
inspiration_slot_1 = [
    "Hextech Flashtraption", "Magical Footwear", "Cash Back"
]
inspiration_slot_2 = [
    "Triple Tonic", "Time Warp Tonic", "Biscuit Delivery"
]
inspiration_slot_3 = [
    "Cosmic Insight", "Approach Velocity", "Jack of All Trades"
]

shards_slot_1 = [
    "Adaptive Force", "Bonus Attack Speed", "Ability Haste"
]
shards_slot_2 = [
    "Adaptive Force", "Bonus Movement Speed", "Bonus % Health"
]
shards_slot_3 = [
    "Bonus Flat Health", "Tenacity and Slow Resist", "Bonus % Health"
]

def randomize_champion(list):
    return random.choice(list)

def randomize_runes(rune_tree):

    random_tree = random.choice(rune_tree)

    random_keystone = None

    random_slot_1 = None

    random_slot_2 = None

    random_slot_3 = None

    if random_tree == "Precision":
        random_keystone = random.choice(precision)
        random_slot_1 = random.choice(precision_slot_1)
        random_slot_2 = random.choice(precision_slot_2)
        random_slot_3 = random.choice(precision_slot_3)

    
    if random_tree == "Domination":
        random_keystone = random.choice(domination)
        random_slot_1 = random.choice(domination_slot_1)
        random_slot_2 = random.choice(domination_slot_2)
        random_slot_3 = random.choice(domination_slot_3)

    if random_tree == "Sorcery":
        random_keystone = random.choice(sorcery)
        random_slot_1 = random.choice(sorcery_slot_1)
        random_slot_2 = random.choice(sorcery_slot_2)
        random_slot_3 = random.choice(sorcery_slot_3)

    if random_tree == "Resolve":
        random_keystone = random.choice(resolve)
        random_slot_1 = random.choice(resolve_slot_1)
        random_slot_2 = random.choice(resolve_slot_2)
        random_slot_3 = random.choice(resolve_slot_3)

    if random_tree == "Inspiration":
        random_keystone = random.choice(inspiration)
        random_slot_1 = random.choice(inspiration_slot_1)
        random_slot_2 = random.choice(inspiration_slot_2)
        random_slot_3 = random.choice(inspiration_slot_3)

    else:
        pass

    return (f"Rune Tree: {random_tree}"), (f"Keystone: {random_keystone}"), (f"Slot 1: {random_slot_1}"), (f"Slot 2: {random_slot_2}"), (f"Slot 3: {random_slot_3}")

def randomize_shards():
    
    random_shard_1 = random.choice(shards_slot_1)
    random_shard_2 = random.choice(shards_slot_2)
    random_shard_3 = random.choice(shards_slot_3)

    return (f"Shard 1: {random_shard_1}, Shard 2: {random_shard_2}, Shard 3: {random_shard_3}")

def main():
    print("~~Champion and Rune Randomizer~~")
    champion = randomize_champion(champions)
    runes = randomize_runes(rune_trees)
    shards = randomize_shards()
    print()
    print(f"Champion: {champion}")
    print()
    print("Runes:")
    for rune in runes:
        print(rune)
    print()
    print(f"Shards:\n{shards}")

if __name__ == "__main__":
    main()
