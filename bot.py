import discord
from discord.ext import commands
from dotenv import load_dotenv
import os

load_dotenv()

intents = discord.Intents.default()

bot = commands.Bot(command_prefix=None, intents=intents)

@bot.event
async def on_ready():
    print("running...")


bot.run(os.environ.get("HEYYOUKEEPTHISDISCORDTOKENSAFE"))