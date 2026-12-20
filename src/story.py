START = "En drake har tagit över bron. Byn behöver din hjälp." "\n Vad heter du?"

SHOP = "Nu är du i affären och det finns ett svärd som kostar 10 guld." "\n Vill du köpa det?"

BRIDGE = "Du kom fram till bron men en drake blockerar vägen." "\n Vill du slåss eller muta den?"

FOREST = "Lite längre in i skogen finns en skadad vandrare." "\n Vill du hjälpa honom?"

MERCHANT = "En handelsman säljer hälsodrycker för 20 guld."

def village_text(name):
    return f"Välkommen {name}, vart vill du gå"

def help_wanderer(player):
    player["health"] = max(0, player["health"] - 5)
    player["experience"] += 10
    return "Du hjälpte vandraren, men fick -5 hälsa och + 10 erfarenhet."

def get_ending(player):
    if player["health"] <= 0:
        return "GAME OVER"

    return f"Grattis {player["name"]} Du klarade äventyret"