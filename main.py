# Imports
import asyncio
from character import Character
import chat
import discord
from discord.ext import commands
from dotenv import load_dotenv
import logging
import os
import party_manager

load_dotenv()
token = os.getenv('DISCORD_TOKEN')
bot_channel_id = os.getenv('CHANNEL_ID')

# Discord Bot Setup
handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()

# Discord Permissions
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

party = party_manager.load_party()

# Discord Events
@bot.event
async def on_ready():
    print(f"{bot.user} is now Online")
        
# Bot Commands
@bot.command()
async def add(ctx, arg1, arg2):
    c = Character(ctx.author, arg1, arg2)
    party.append(c)
    await ctx.send(f"{ctx.author} added {arg1} the {arg2} as their character!")

@bot.command()
async def list(ctx):
    if not party:
        await ctx.send("There are no character in the party yet")
        return

    message = "**Party Members:**\n"
    
    for char in party:
        message += (
            f"User: {char.user}\n"
            f"Character: {char.name}\n"
            f"Class: {char.dnd_class}\n\n"
        )

    await ctx.send(message)
        
@bot.command()
async def start(ctx):
    if not party:
        await ctx.send("There are no characters in the party yet")
        await ctx.send("You can add characters with !add \"character name\" class")
        return
    
    await ctx.send(f"{ctx.author} started a session")
    async with ctx.typing():
        loop = asyncio.get_event_loop()
        print("Accessing ChatBot...")
        response = await loop.run_in_executor(None, chat.get_start_response, party)
        print("Response Received...")

    if len(response) <= 2000:
        await ctx.send(response)
    else:
        chunks = [response[i:i+2000] for i in range(0, len(response), 2000)]
        for chunk in chunks:
            await ctx.send(chunk)

@bot.command()
async def play(ctx, *, message):
    if not party:
        await ctx.send("There are no characters in the party yet")
        await ctx.send("You can add characters with !add \"character name\" class")
        return

    async with ctx.typing():
        loop = asyncio.get_event_loop()
        
        player_char = None
        for char in party:
            if char.user == ctx.author:
                player_char = char
                break

        message = f"{player_char.name} {message}"
            
        response = await loop.run_in_executor(None, chat.respond, message)
        print("Response Sent...")

    if len(response) <= 2000:
        await ctx.send(response)
    else:
        chunks = [response[i:i+2000] for i in range(0, len(response), 2000)]
        for chunk in chunks:
            await ctx.send(chunk)
            
@bot.command()
async def save(ctx):
    # save party
    party_manager.save_party(party)
    await ctx.send("Party Saved")

    #save model


bot.run(token, log_handler=handler, log_level = logging.DEBUG)

