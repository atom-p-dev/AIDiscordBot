import json
from character import Character

PARTY_FILE = 'party.json'

def save_party(party):
    party_data = [
        {
            'user_name': str(char.user),
            'name': str(char.name),
            'dnd_class': str(char.dnd_class),
        }
        for char in party
    ]

    with open(PARTY_FILE, 'w') as f:
        json.dump(party_data, f, indent=4)
    print(f"Party saved: {len(party)} characters")

def load_party():
    try:
        with open(PARTY_FILE, 'r') as f:
            party_data = json.load(f)

        party = []
        for char_data in party_data:
            c = Character(char_data['user'], char_data['name'], char_data['dnd_class'])
            party.append(c)

        print(f"Party loaded: {len(party)} characters")
        return party
    except FileNotFoundError:
        print("No saved party found")
        return []
    except json.JSONDecodeError:
        print("Error: Corrupted party file, starting new party")
        return []

def clear_party():
    try:
        with open(PARTY_FILE, 'w') as f:
            json.dump([], f)
        print("Party cleared")
    except Exception as e:
        print(f"Error clearing party: {e}")
