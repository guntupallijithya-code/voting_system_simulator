import random

def generate_preferences(num_voters, candidates):
    preferences = []
    
    for _ in range(num_voters):
        prefs = candidates[:]
        random.shuffle(prefs)
        preferences.append(prefs)

    return preferences