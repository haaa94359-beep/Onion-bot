import discord, os
from discord.ext import commands
intents = discord.Intents.all()
bot = commands.Bot(command_prefix="&", intents=intents, help_command=None)

@bot.event
async def on_ready():
    print(f"Online: {bot.user}")
    await bot.change_presence(activity=discord.Game(name="&help | Onion"))

@bot.command()
async def help(ctx):
    e = discord.Embed(title="𝕺𝖓𝖎𝖔𝖓 𝕏 𝕬𝖓𝖔𝖓𝖞𝖒𝖔𝖚𝖘", description="Bot mghribi 🇲🇦", color=0x000000)
    e.add_field(name="INFO", value="`&avatar` `&userinfo` `&id`", inline=False)
    e.add_field(name="MOD", value="`&clear 10` `&kick` `&ban`", inline=False)
    e.add_field(name="FUN", value="`&onion` `&ping`", inline=False)
    await ctx.send(embed=e)

@bot.command()
async def onion(ctx):
    await ctx.send("𝕺𝖓𝖎𝖔𝖓  𝕏  𝕬𝖓𝖔𝖓𝖞𝖒𝖔𝖚𝖘 💀")

@bot.command()
async def ping(ctx):
    await ctx.send(f"Pong {round(bot.latency*1000)}ms")

@bot.command()
async def avatar(ctx, m: discord.Member=None):
    m=m or ctx.author
    await ctx.send(m.display_avatar.url)

@bot.command()
async def clear(ctx, n:int=10):
    await ctx.channel.purge(limit=n+1)
    await ctx.send(f"Mse7t {n} ✅", delete_after=2)

bot.run(os.environ.get("TOKEN"))
