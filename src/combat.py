DRAGON_STRENGTH = 20

def combat(player):
    if player["weapon"] >= 20:
        player["health"] = max(0, player["health"] - 20)
        player["gold"] += 20
        player["experience"] += 20
        return True

    player["health"] = max(0, player["health"] - 40)
    return False