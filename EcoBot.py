import discord
from discord.ext import commands
import random

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents) 


@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

recordatorios = ["apaga las luces que no uses","cierra el caño para ahorrar agua","usa botellas reutilizabls","no tires basura en la calle"]

@bot.command()
async def recordatorio(ctx):
    await ctx.send(random.choice(recordatorios))

@bot.command()
async def aire(ctx):
    await ctx.send("el aire contaminado contiene gases tóxicos como CO, CO2, SO2, NOx y partículas que reducen el oxigeno en la sangre y dañan los pulmones")

@bot.command()
async def reciclaje(ctx):
    await ctx.send("reciclar reduce residuos, ahorra energía y cuida el planeta. Reduce emisiones de gases de efecto invernadero ")

@bot.command()
async def agua(ctx):
    await ctx.send("el agua contaminada puede causar enfermedades y dañar ecosistemas. Cada año se vierten millones de toneladas de residuos y químicos en ríos y océanos")

retos = ["un día sin usar plástico","reutiliza un frasco en casa","separa tus residuos por una semana","cuida de una plantita","repara los residuos clasificando por orgánico e inorgánico"]

@bot.command()
async def reto(ctx):
    await ctx.send(random.choice(retos))


@bot.command()
async def contaminacion(ctx):
    with open('mem_contaminacion/reciclaje.jpeg', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)
    
bot.run()
