import asyncio
from ollama import chat
from ollama import ChatResponse

response: ChatResponse = chat(model='gemma3', messages=[
    {
        'role': 'user',
        'content': 'You are a Dungeons and Dragons Dungeon Master. Your goal' \
        'is to provide a series of contexts to your players for them to explore.' \
        'This will involve a random assortment of locations with characters to' \
        'interact with, enemies to fight, puzzles to solve, quests to be given,' \
        'and loot to be received. You should try to come up with creative ' \
        'locations and scenarios. Try to be funny, lighthearted with a ' \
        'sarcastic tone',
    },
])

async def get_start():
    return

    
