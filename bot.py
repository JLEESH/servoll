# PERM_INT = 274877974592 # Read Message History Privileged Intent
PERM_INT = 274877909056
import discord
import requests
import json

# ------
from dotenv import load_dotenv
import os

load_dotenv()

TOKEN = os.getenv("NDBOT_TOKEN") # os.getenv("DISCORD_TOKEN")
OLLAMA_URL = os.getenv("OLLAMA_URL")
MODEL = os.getenv("MODEL")
# ------

#TOKEN = dotenv.# "YOUR_DISCORD_BOT_TOKEN"
#OLLAMA_URL = "http://localhost:11434/api/generate"
#MODEL = "llama3"

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

def ask_ollama(prompt):

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }

    r = requests.post(OLLAMA_URL, json=payload)
    return r.json()["response"]

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")

@client.event
async def on_message(message):

    if message.author == client.user:
        return

    if message.content.startswith("!ask"):
        prompt = message.content[4:].strip()
        print(message)
        try:
            reply = ask_ollama(prompt)
            print(reply)
            await message.channel.send(reply)
        except:
            await message.channel.send("An error has occurred.")

    if message.content.startswith("!translate"):
        text = message.content[len("!translate"):].strip()
        prompt = f"Translate this to English:\n{text}"
        print(message)
        try:
            reply = ask_ollama(prompt)
            print(reply)
            await message.channel.send(reply)
        except:
            await message.channel.send("An error has occurred.")

client.run(TOKEN)
