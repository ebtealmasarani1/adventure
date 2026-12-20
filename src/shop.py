SWORD_PRICE = 10
POTION_PRICE = 20
BRIBE_PRICE = 10

def buy_item(gold, price):
    if gold >= price:
        return gold - price, True
    return gold, False

def buy_sword(player):
    if player["has_sword"]:
        return "Du har redan ett svärd."

    player ["gold"], success = buy_item(player["gold"], 10)

    if success:
        player["has_sword"] = True
        player["weapon"] += 10
        return "Du köpte ett svärd."

    return "Du har inte tillräckligt med guld."

def buy_potion(player):
    player["gold"], success = buy_item(player["gold"], 20)

    if success:
        player["health"] = min(100, player["health"] + 30)
        return "Du köpte en hälsodryck och fick 30 hälsa."
    

        

    return "Tyvärr, du har inte tillräckligt med guld"