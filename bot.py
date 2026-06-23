import os
import discord

from dotenv import load_dotenv
from groq import Groq

from ai import ask_ai
from file_manager import extract_files

# Chargement du .env
load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Mets ici l'ID de ton salon IA
IA_CHANNEL_ID = 1518965859110883409

# Client Groq
client_groq = Groq(api_key=GROQ_API_KEY)

# Discord intents
intents = discord.Intents.default()
intents.message_content = True

bot = discord.Client(intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Connecté en tant que {bot.user}")

@bot.event
async def on_message(message):

    # Ignore les bots
    if message.author.bot:
        return

    # Ignore les autres salons
    if message.channel.id != IA_CHANNEL_ID:
        return

    user_id = str(message.author.id)

    try:

        async with message.channel.typing():

            answer = ask_ai(
                client_groq,
                user_id,
                message.content
            )

            files = extract_files(answer)

            # Si l'IA a généré des fichiers
            if files:

                discord_files = []

                for path in files:

                    if os.path.exists(path):

                        discord_files.append(
                            discord.File(path)
                        )

                if discord_files:

                    await message.channel.send(
                        "📦 Projet généré :",
                        files=discord_files
                    )

                else:

                    await message.channel.send(
                        "❌ Impossible de générer les fichiers."
                    )

            # Réponse texte normale
            else:

                # Discord limite à 2000 caractères
                if len(answer) > 1900:

                    for i in range(0, len(answer), 1900):

                        await message.channel.send(
                            answer[i:i + 1900]
                        )

                else:

                    await message.channel.send(answer)

    except Exception as e:

        await message.channel.send(
            f"❌ Erreur : {str(e)}"
        )

bot.run(DISCORD_TOKEN)