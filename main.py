
import chat
import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os

load_dotenv()
token = os.getenv('DISCORD_TOKEN')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()

# Discord Permissions
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

msg = chat.get_start()

@bot.event
async def on_ready():
    print(f"{bot.user.name} is now Online")

@bot.command
async def start(ctx):
    await ctx.send(msg)

bot.run(token, log_handler=handler, log_level = logging.DEBUG)
