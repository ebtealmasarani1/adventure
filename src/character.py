def new_player(name):
    return {
        "name": name,
        "gold": 10,
        "health": 100,
        "weapon": 10,
        "has_sword": False,
        "experience": 0,
        "passed_bridge": False
    }

def status_text(player):
    return f"❤️ Hälsa: {player['health']} | 💰 Guld: {player['gold']} | ⚔️ Erfarenhet: {player['experience']}"

def score(player):
    return player["gold"] + player["health"] + player["experience"]