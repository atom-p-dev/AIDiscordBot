# Imports
import asyncio
import chat
import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os

load_dotenv()
token = os.getenv('DISCORD_TOKEN')
bot_channel_id = os.getenv('CHANNEL_ID')

# Discord Bot Setup
handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()

# Discord Permissions
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

# Discord Events
@bot.event
async def on_ready():
    print(f"{bot.user} is now Online")
        
# Bot Commands
@bot.command()
async def start(ctx):
    async with ctx.typing():
        loop = asyncio.get_event_loop()
        print("Accessing ChatBot...")
        response = await loop.run_in_executor(None, chat.get_start_response)
        print("Response Received...")

    if len(response) <= 2000:
        await ctx.send(response)
    else:
        chunks = [response[i:i+2000] for i in range(0, len(response), 2000)]
        for chunk in chunks:
            await ctx.send(chunk)

bot.run(token, log_handler=handler, log_level = logging.DEBUG)

