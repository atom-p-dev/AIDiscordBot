from character import Character
import json
import ollama

# Model conversation history for saving/loading
conversation_history = []

def get_start_response(party):

    global conversation_history

    # Create party string for the model
    players = ", ".join([f"{char.name} the {char.dnd_class}" for char in party])

    # Provide starting model behavior with 'system' role
    print("Getting Starting Response...")
    system_msg = {
            'role': 'system',
            'content': (
                'You are a Dungeons and Dragons Dungeon Master. Your goal' \
                'is to provide a series of contexts to your players for them to explore.' \
                'This will involve a random assortment of locations with characters to' \
                'interact with, enemies to fight, puzzles to solve, quests to be given,' \
                'and loot to be received. You should try to come up with creative ' \
                'locations and scenarios. Try to be funny, lighthearted with a ' \
                'sarcastic tone. Responses will be sent to you prefaced by the ' \
                f'player\'s name. Today\'s players are: {players}.' 
            )
        }

    # Start prompt
    usr_msg = {
        'role': 'user',
        'content': 'Start the Adventure!'
    }
    # Initialize conversation history with system and start prompt
    conversation_history = [system_msg, usr_msg]

    response = ollama.chat(model='gemma3', messages=conversation_history)
    
    # Add bot response to history
    bot_msg = {
        'role': 'assistant',
        'content': response['message']['content']
    }
    conversation_history.append(bot_msg)

    print("Response Generated...")    
    return response['message']['content']

def respond(msg):
    return
