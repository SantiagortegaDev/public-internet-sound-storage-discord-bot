import discord
from discord.ext import commands
from dotenv import load_dotenv
import os
import requests

load_dotenv()

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix=None, intents=intents)

@bot.event
async def on_ready():
    print("running...")
    await bot.tree.sync()

@bot.tree.command(name="join", description="join your voice channel")
async def join(interaction: discord.Interaction):
    voice = interaction.user.voice
    if voice is None:
      await interaction.response.send_message(f"i don't see you in a voice channel")
    else:
       if interaction.user.voice.channel.permissions_for(interaction.guild.me).connect:
          voicebot=await voice.channel.connect()
       else:
          await interaction.response.send_message("hey, i know the owner of this server, give me perms to join")
       if voicebot.is_connected():
          await interaction.response.send_message("done")   
       
@bot.tree.command(name="kick", description="get out of my voice channel")
async def kick(interaction: discord.Interaction):
   voice = interaction.guild.voice_client
   if voice is None:
      await interaction.response.send_message("what do you mean? i'm not in any channel")
   else:
      voicebot=await voice.disconnect()
      await interaction.response.send_message("done")
   

bot.run(os.environ.get("HEYYOUKEEPTHISDISCORDTOKENSAFE"))