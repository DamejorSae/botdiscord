from discord.ext import commands
import discord
import random
import os
import requests

BOT_TOKEN = ("")
CHANNEL_ID = 838183601609900052

API_URL = f"https://api.henrikdev.xyz/valorant/v2/mmr/br/capuzzo/lwi"
API_TOKEN = ""

headers = {
    "Authorization": API_TOKEN
}

bot = commands.Bot(
    command_prefix="!",
    intents=discord.Intents.all()
)

@bot.event 
async def on_ready():
    print(" . ")

    channel = await bot.fetch_channel(CHANNEL_ID)

    if channel:
        await channel.send(" . ")

@bot.command()
async def rank(ctx, regiao, nome, tag):



    API_URL = f"https://api.henrikdev.xyz/valorant/v2/mmr/{regiao}/{nome}/{tag}"

    resposta = requests.get(
        API_URL,
        headers=headers
    )

    if resposta.status_code == 200:

        dados = resposta.json()

        nome_jogador = dados["data"]["name"]
        tag_jogador = dados["data"]["tag"]
        elo = dados["data"]["current_data"]["currenttierpatched"]
        rr = dados["data"]["current_data"]["ranking_in_tier"]
        maior_elo = dados["data"]["highest_rank"]["patched_tier"]

        imagem_elo = dados["data"]["current_data"]["images"]["large"]

        embed = discord.Embed(
            title=f"Rank de {nome_jogador}#{tag_jogador}",
            color=discord.Color.red()
        )

        embed.add_field(
            name="🏆 Elo Atual",
            value=elo,
            inline=False
        )

        embed.add_field(
            name="⭐ RR",
            value=rr,
            inline=True
        )

        embed.add_field(
            name="🥇 Maior Elo",
            value=maior_elo,
            inline=True
        )

        embed.set_thumbnail(url=imagem_elo)

        await ctx.send(embed=embed)

    else:
        await ctx.send(f"Erro {resposta.status_code}")

@bot.command()
async def apiteste(ctx):

    resposta = requests.get(
        API_URL,
        headers=headers
    )

    await ctx.send(f"Status da API: {resposta.status_code}")

    if resposta.status_code == 200:
        await ctx.send(" API funcionando!")

    else:
        await ctx.send(f"Erro!\n{resposta.text}")

@bot.command()
async def sixseven(ctx):
    await ctx.send("SIX SEVEN!")

@bot.command()
async def jogadores(ctx, *jogadores):

    if len(jogadores) == 0:
        await ctx.send("Nenhum jogador foi mencionado.")
        return

    lista_jogadores = list(jogadores)
    random.shuffle(lista_jogadores)

    metade = len(lista_jogadores) // 2

    time1 = lista_jogadores[:metade]
    time2 = lista_jogadores[metade:]

    times = [
        ("Arsenal", "<:Arsenal_FCsvg:1516544756077957373>"),
        ("Real Madrid", "<:Real_Madrid_CF_logosvg:1516543769355358360>"),
        ("PSG", "<:PSG:1516543442946359456>"),
        ("Manchester City", "<:Manchester_City_Football_Club:1516544787531038740>"),
        ("Barcelona", "<:FCBarcelonasvg:1516543470477644039>"),
        ("Liverpool", "<:primary_logo_on_secondary_color:1516545725155246142>"),
        ("Bayern Munich", "<:Bayern:1516551064214700137>"),
    ]

    time1_info, time2_info = random.sample(times, 2)

    nome_time1, emoji_time1 = time1_info
    nome_time2, emoji_time2 = time2_info

    texto_time1 = "\n".join(
        f"{numero}. {jogador}"
        for numero, jogador in enumerate(time1, start=1)
    )

    texto_time2 = "\n".join(
        f"{numero}. {jogador}"
        for numero, jogador in enumerate(time2, start=1)
    )

    await ctx.send(
        f"🏆 **TIMES SORTEADOS** 🏆\n\n"
        f"{emoji_time1} **{nome_time1}**\n"
        f"━━━━━━━━━━━━━━\n"
        f"{texto_time1}\n\n"
        f"{emoji_time2} **{nome_time2}**\n"
        f"━━━━━━━━━━━━━━\n"
        f"{texto_time2}"
    )

@bot.command()
async def ajudar(ctx):
    await ctx.send(
        "Eu nao consigo te ajudar, espero ter ajudado, se precisar de mais ajuda, chame o video gamer67"
    )

@bot.command()
async def ajuda(ctx):
    await ctx.send(
        "Comandos disponíveis:\n"
        "!sixseven - Responde com 'SIX SEVEN!'\n"
        "!jogadores [jogador1] [jogador2] ... - Sorteia jogadores em dois times\n"
        "!ajuda - Exibe esta mensagem de ajuda"
    )

bot.run(BOT_TOKEN)
