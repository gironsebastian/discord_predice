import wikipedia
import random
import discord
from discord.ext import commands
from bot_logic import gen_pass
from dotenv import load_dotenv
from utils import get_class
import os
import uuid

# ================== CONFIGURACIÓN ==================

# Carga las variables del archivo .env
load_dotenv()

# Token del bot (en ejecución real usa la variable, aquí puedes dejar "TOKEN")
TOKEN = os.getenv("DISCORD_TOKEN")

# Configuración de intents (necesarios para comandos y mensajes)
intents = discord.Intents.default()
intents.message_content = True  # Permite leer mensajes
intents.members = True          # Permite info de miembros

# Crear el bot
bot = commands.Bot(command_prefix="!", intents=intents)

# ================== EVENTOS ==================


@bot.event
async def on_ready():
    # Se ejecuta cuando el bot se conecta correctamente
    print(f"Conectado como: {bot.user}")

# ================== COMANDOS ==================


@bot.command()
async def check(ctx):
    """
    Recibe una imagen y la clasifica usando un modelo TensorFlow Lite
    """
    if not ctx.message.attachments:
        await ctx.send("❌ Olvidaste la imagen")
        return

    for attachment in ctx.message.attachments:
        # Nombre único para evitar sobrescribir archivos
        unique_name = f"{uuid.uuid4()}_{attachment.filename}"
        await attachment.save(unique_name)

        try:
            result = get_class(
                model_path="model.tflite",
                labels_path="labels.txt",
                image_path=unique_name
            )
            await ctx.send(f"🤖 El modelo predice: {result}")

        except Exception as e:
            await ctx.send(f"⚠️ Error al procesar la imagen: {e}")


@bot.command(name="infofile")
async def infofile(ctx):
    """
    Guarda cualquier archivo adjunto
    """
    if not ctx.message.attachments:
        await ctx.send("❌ ¡Olvidaste el adjunto!")
        return

    for attachment in ctx.message.attachments:
        unique_name = f"{uuid.uuid4()}_{attachment.filename}"
        await attachment.save(unique_name)
        await ctx.send(f"📁 Archivo guardado como: {unique_name}")


@bot.command()
async def info(ctx):
    await ctx.send(f"¡Hola {ctx.author.name}! 🤖 Soy un bot conectado como {bot.user}")


@bot.command()
async def password(ctx):
    await ctx.send(f"🔐 Tu contraseña es: {gen_pass(10)}")


@bot.command()
async def coin(ctx):
    await ctx.send(f"🪙 Salió: {random.choice(['Cara', 'Cruz'])}")


@bot.command()
async def dice(ctx):
    await ctx.send(f"🎲 Salió: {random.randint(1, 6)}")


@bot.command()
async def hello(ctx):
    await ctx.send(f"👋 ¡Hola {ctx.author.name}!")


@bot.command()
async def joined(ctx, member: discord.Member = None):
    member = member or ctx.author
    await ctx.send(
        f"📅 {member.name} se unió {discord.utils.format_dt(member.joined_at)}"
    )


@bot.command()
async def add(ctx, left: int, right: int):
    await ctx.send(f"➕ Resultado: {left + right}")


@bot.command()
async def com(ctx):
    """
    Muestra la lista de comandos disponibles
    """
    lista = [
        "!info - Información del bot",
        "!coin - Lanzar una moneda",
        "!dice - Lanzar un dado",
        "!hello - Saludo",
        "!joined [@usuario] - Fecha de ingreso",
        "!add <num1> <num2> - Sumar números",
        "!say <mensaje> - Repetir mensaje",
        "!wiki <tema> - Buscar en Wikipedia",
        "!password - Generar contraseña",
        "!infofile - Guardar archivo adjunto",
        "!check - Analizar imagen con modelo",
    ]
    await ctx.send("📜 **Lista de comandos:**\n" + "\n".join(lista))


@bot.command()
async def say(ctx, *, mensaje):
    await ctx.send(mensaje)

# ================== WIKIPEDIA ==================


def buscar_wikipedia(consulta):
    wikipedia.set_lang("es")
    try:
        return wikipedia.summary(consulta, sentences=4)
    except wikipedia.exceptions.DisambiguationError:
        return f"⚠️ La búsqueda '{consulta}' es ambigua."
    except wikipedia.exceptions.PageError:
        return f"❌ No se encontró ningún artículo sobre '{consulta}'."


@bot.command()
async def wiki(ctx, *, consulta):
    await ctx.send(buscar_wikipedia(consulta))

# ================== INICIO DEL BOT ==================

# Usa TOKEN real al ejecutar
bot.run("TOKEN")
