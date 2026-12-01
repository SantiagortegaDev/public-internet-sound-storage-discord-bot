import discord
from discord.ext import commands
from dotenv import load_dotenv
import os
import requests
import json
import io
import asyncio
import random

load_dotenv()

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix=None, intents=intents)

class playmodal(discord.ui.Modal, title="Play"):
    def __init__(self, count):
       super().__init__()
       self.count= count
       display=discord.ui.TextDisplay(content=f"-# **{count} Uploads**")
       self.number = discord.ui.TextInput(label=f"{count} Uploads", placeholder="Enter number...", required=False)
       display2= discord.ui.TextDisplay(content="-# <:cursor:1577330994296397874> Try 1")
       #self.add_item(display)
       self.add_item(self.number)
       self.add_item(display2)
    async def on_submit(self, interaction: discord.Interaction):
        number = self.number.value
        if not number.isdigit():
            await interaction.response.send_message("<:cursor:1577330994296397874> write a number not a string")
        if int(number) <= int(self.count):
            voice = interaction.guild.voice_client
            voice.stop()
            data = requests.get(f"https://piss-api.towbinr.workers.dev/api/audio/{number}", headers={
                "Origin": "https://publicinternetsoundstorage.net",
                "Referer": "https://publicinternetsoundstorage.net/"
            })
            print(data.status_code, data.headers.get("content-type"), len(data.content))
            audio = io.BytesIO(data.content)
            voice.play(discord.PCMVolumeTransformer(
                discord.FFmpegPCMAudio(audio, pipe=True, options="-vn")),
                after=lambda e: print("error: ", e)
            )
            await interaction.response.send_message("<:cd:1577330999510049088> done")
            await bot.change_presence(activity=discord.Activity(type=discord.ActivityType.listening, name=f"{number}"))
            while voice.is_playing() or voice.is_paused():
                await asyncio.sleep(1)

            await bot.change_presence(activity=None)
        else:
            await interaction.response.send_message("<:reloj_arena:1577330981646508213> enter a upload from the present not the future")
          

@bot.event
async def on_ready():
    print("running...")
    await bot.tree.sync()

@bot.tree.command(name="join", description="join your voice channel")
async def join(interaction: discord.Interaction):
    voice = interaction.user.voice
    if voice is None:
      await interaction.response.send_message(f"<:lupa:1577330983840260127> i don't see you in a voice channel")
    else:
       if interaction.user.voice.channel.permissions_for(interaction.guild.me).connect:
          voicebot=await voice.channel.connect()
       else:
          await interaction.response.send_message("<:disquete:1577330991356321792> hey, i know the owner of this server, give me perms to join")
       if voicebot.is_connected():
          await interaction.response.send_message("<:computador:1577330997241061417> done")   
       else:
          await interaction.response.send_message("<:reloj_arena:1577330981646508213> hey, ummmm, this is weird, but... it's seems that an error happend, try again, you know")
       
@bot.tree.command(name="kick", description="get out of my voice channel")
async def kick(interaction: discord.Interaction):
   voice = interaction.guild.voice_client
   if voice is None:
      await interaction.response.send_message("<:cursor:1577330994296397874> what do you mean? i'm not in any channel")
   else:
      voicebot=await voice.disconnect()
      await interaction.response.send_message("<:computador:1577330997241061417> done")

@bot.tree.command(name="playlist", description="create and see your playlist")
async def playlist(interaction: discord.Interaction):
   await interaction.response.send_message("<:libreta:1577330986931454002> just write it down in a notebook, the idea is to stop the algorithms to take control")

@bot.tree.command(name="play", description="play a sound")
async def play(interaction: discord.Interaction):
   voice = interaction.guild.voice_client
   if voice is None:
      await interaction.response.send_message("<:computador:1577330997241061417> fun fact: to play music i need to be in a channel")
   else:   
     headers = {
         "Origin": "https://publicinternetsoundstorage.net",
         "Referer": "https://publicinternetsoundstorage.net/"
     }
     data=requests.get("https://piss-api.towbinr.workers.dev/api/count", headers=headers)
     data= data.json()
     count=str(data["count"])
     await interaction.response.send_modal(playmodal(count))


@bot.tree.command(name="stop", description="stop the sound")
async def stop(interaction: discord.Interaction):
    voice = interaction.guild.voice_client
    if voice is None:
          await interaction.response.send_message("<:cursor:1577330994296397874> man, i'm quiet")
    else:  
      voice.stop()
      await interaction.response.send_message("<:cd:1577330999510049088> done")

@bot.tree.command(name="upload", description="upload your own sound")
async def stop(interaction: discord.Interaction):
    await interaction.response.send_message("<:disquete:1577330991356321792> upload it at: https://publicinternetsoundstorage.net and listen it in the bot")  

@bot.tree.command(name="volume", description="it's too loud man")
async def volume(interaction: discord.Interaction, level: int):
    voice = interaction.guild.voice_client
    if voice is None:
            await interaction.response.send_message("<:cursor:1577330994296397874> i don't hear anything")
    else:  
      interaction.guild.voice_client.source.volume = level / 100
      await interaction.response.send_message("<:altavoz:1577331003754545415> done")

@bot.tree.command(name="random", description="plays a random sound")
async def random2(interaction: discord.Interaction):
   voice = interaction.guild.voice_client
   if voice is None:
      await interaction.response.send_message("<:cursor:1577330994296397874> voice channel, you know? v-o-i-c-e c-h-a-n-n-e-l")
   else:   
     headers = {
         "Origin": "https://publicinternetsoundstorage.net",
         "Referer": "https://publicinternetsoundstorage.net/"
     }
     data=requests.get("https://piss-api.towbinr.workers.dev/api/count", headers=headers)
     data= data.json()
     count=str(data["count"])
     voice.stop()
     number= random.randint(1, int(count))
     data = requests.get(f"https://piss-api.towbinr.workers.dev/api/audio/{number}", headers={
         "Origin": "https://publicinternetsoundstorage.net",
         "Referer": "https://publicinternetsoundstorage.net/"
     })
     print(data.status_code, data.headers.get("content-type"), len(data.content))
     audio = io.BytesIO(data.content)
     voice.play(discord.PCMVolumeTransformer(
         discord.FFmpegPCMAudio(audio, pipe=True, options="-vn")),
         after=lambda e: print("error: ", e)
     )
     await interaction.response.send_message("<:cd:1577330999510049088> done")
     await bot.change_presence(activity=discord.Activity(type=discord.ActivityType.listening, name=f"{number}"))
     while voice.is_playing() or voice.is_paused():
         await asyncio.sleep(1)
     
     await bot.change_presence(activity=None)

bot.run(os.environ.get("HEYYOUKEEPTHISDISCORDTOKENSAFE"))