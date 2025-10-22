import os
import discord
from discord.ext import commands
from discord import FFmpegPCMAudio

TOKEN = os.environ.get("MTQxMzczNjg1NDkwMDk2OTYwNA.GoidQA.Z2zPsxG5KkBCnhgAroEKNdQ_326TuUFf4q-b7E")
GUILD_ID = int(os.environ.get("GUILD_ID"))
VOICE_CHANNEL_ID = int(os.environ.get("VOICE_CHANNEL_ID"))

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.members = True
intents.voice_states = True

bot = commands.Bot(command_prefix="!", intents=intents)
voice_client = None

# -----------------------------
# Entrar automaticamente na call
# -----------------------------
@bot.event
async def on_ready():
    global voice_client
    print(f"{bot.user} está online!")
    guild = bot.get_guild(GUILD_ID)
    if guild:
        channel = guild.get_channel(VOICE_CHANNEL_ID)
        if channel and isinstance(channel, discord.VoiceChannel):
            voice_client = await channel.connect()
            print(f"Conectado automaticamente ao canal: {channel.name}")
        else:
            print("Canal de voz não encontrado!")
    else:
        print("Servidor não encontrado!")

# -----------------------------
# Comandos para controlar call
# -----------------------------
@bot.command()
async def entrar(ctx):
    global voice_client
    channel = ctx.author.voice.channel
    if channel:
        voice_client = await channel.connect()
        await ctx.send(f"Entrei no canal: {channel.name}")
    else:
        await ctx.send("Você não está em nenhum canal de voz.")

@bot.command()
async def sair(ctx):
    global voice_client
    if voice_client:
        await voice_client.disconnect()
        voice_client = None
        await ctx.send("Saí do canal de voz.")
    else:
        await ctx.send("Não estou em nenhum canal de voz.")

@bot.command()
async def tocar(ctx, url: str = "audio.mp3"):
    global voice_client
    if voice_client and voice_client.is_connected():
        source = FFmpegPCMAudio(url)
        voice_client.play(source)
        await ctx.send(f"Tocando: {url}")
    else:
        await ctx.send("Não estou em nenhum canal de voz.")

@bot.command()
async def ping(ctx):
    await ctx.send("Pong!")

# -----------------------------
# Rodar o bot
# -----------------------------
bot.run(TOKEN)
