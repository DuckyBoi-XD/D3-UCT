import json
import os
import crypto

def get_config_dir():
    '''Return platform-appropriate config directory'''
    return os.path.expanduser("~/.config/D3-UCT")

def load_game(): # access save file -JSON
    '''loading save file - returns pat game data'''
    global savefile_value
    config_dir = get_config_dir()
    save_path = os.path.join(config_dir, "D3-UCT.bin")
    try:
        with open(save_path, "rb") as f:
            encoded_bytes = f.read()
            json_str = crypto.decode_save(encoded_bytes)
            data = json.loads(json_str)
            savefile_value = 1
            return (data.get("Chips", [5, 2, 1, 0, 0, 0, 0, 0, 0, 0]),
                    data.get("Settings", {"payment" : "chips"}),
                    data.get("Global Stats", {"money" : 25, "rounds" : 0, "wins" : 0, "loses": 0, "money peak" : 0}),
                    data.get("Uncrossable Stats", {"rounds" : 0, "wins" : 0, "loses" : 0, "money won" : 0, "money spent" : 0, "money profit" : 0}),
                    data.get("Crash Stats", {"rounds" : 0, "wins" : 0, "loses" : 0, "money won" : 0, "money spent" : 0, "money profit" : 0}),
                    data.get("Tower Stats", {"rounds" : 0, "wins" : 0, "loses" : 0, "money won" : 0, "money spent" : 0, "money profit" : 0})
                    )
                    
    except FileNotFoundError:
        savefile_value = 2
        return [5, 2, 1, 0, 0, 0, 0, 0, 0, 0], {"payment" : "chips"}, {"money" : 2500000000000, "rounds" : 0, "wins" : 0, "loses": 0, "money peak" : 0}, {"rounds" : 0, "wins" : 0, "loses" : 0, "money won" : 0, "money spent" : 0, "money profit" : 0}, {"rounds" : 0, "wins" : 0, "loses" : 0, "money won" : 0, "money spent" : 0, "money profit" : 0}, {"rounds" : 0, "wins" : 0, "loses" : 0, "money won" : 0, "money spent" : 0, "money profit" : 0}
    except (ValueError, json.JSONDecodeError) as error:
        print(f"Corrupted save file - using defaults. Error: {error}")
        savefile_value = 3  
        return [5, 2, 1, 0, 0, 0, 0, 0, 0, 0], {"payment" : "chips"}, {"money" : 25, "rounds" : 0, "wins" : 0, "loses": 0, "money peak" : 0}, {"rounds" : 0, "wins" : 0, "loses" : 0, "money won" : 0, "money spent" : 0, "money profit" : 0}, {"rounds" : 0, "wins" : 0, "loses" : 0, "money won" : 0, "money spent" : 0, "money profit" : 0}, {"rounds" : 0, "wins" : 0, "loses" : 0, "money won" : 0, "money spent" : 0, "money profit" : 0}

def save_game(chips = None, settings = None, global_stats = None, uncrossable_stats = None, crash_stats = None, tower_stats = None):
    '''saving game data'''
    if chips is None:
        chip_info = CHIPS
    if settings is None:
        settings = SETTINGS
    if global_stats is None:
        global_stats = GLOBAL_STATS
    if uncrossable_stats is None:
        uncrossable_stats = UNCROSSABLE_STATS
    if crash_stats is None:
        crash_stats = CRASH_STATS
    if tower_stats is None:
        tower_stats = TOWER_STATS

        

    data = {
        "Chips": chip_info,
        "Settings": settings,
        "Global Stats": global_stats,
        "Uncrossable Stats": uncrossable_stats,
        "Crash Stats": crash_stats,
        "Tower Stats": tower_stats,
    }
    json_str = json.dumps(data)
    encoded_bytes = crypto.encode_save(json_str)
    config_dir = get_config_dir()
    os.makedirs(config_dir, exist_ok=True)
    save_path = os.path.join(config_dir, "D3-UCT.bin")
    with open(save_path, "wb") as f:
        f.write(encoded_bytes)

CHIPS, SETTINGS, GLOBAL_STATS, UNCROSSABLE_STATS, CRASH_STATS, TOWER_STATS = load_game()