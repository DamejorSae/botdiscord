from discord.ext import commands
import discord
import random
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = 1511438871764795582

bot = commands.Bot(command_prefix="!", intents=discord.Intents.all())

has_sent = False

@bot.event
async def on_ready():
    global has_sent
    print("Video gamer67 ta plonto")

    if has_sent:
        return

    channel = await bot.fetch_channel(CHANNEL_ID)
    await channel.send("Video gamer67 ta plonto farmando aura e preparado capitão!")

    has_sent = True

@bot.command()
async def sixseven(ctx):
    await ctx.send("SIX SEVEN!")

@bot.command()
async def jogadores(ctx, *jogadores):
    if not jogadores:
        await ctx.send("Nenhum jogador foi mencionado.")
        return

    lista = list(jogadores)
    random.shuffle(lista)

    metade = len(lista) // 2
    time1 = lista[:metade]
    time2 = lista[metade:]

    await ctx.send(f"Time 1: {time1}\nTime 2: {time2}")

@bot.command()
async def ajuda(ctx):
    await ctx.send(
        "!sixseven\n!jogadores\n!ajuda"
    )

bot.run(BOT_TOKEN)