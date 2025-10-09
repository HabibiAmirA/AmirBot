import discord
import requests
import asyncio
import os

TOKEN = os.environ["TOKEN"]
TWITCH_CLIENT_ID = os.environ["TWITCH_CLIENT_ID"]
TWITCH_ACCESS_TOKEN = os.environ["TWITCH_ACCESS_TOKEN"]
CHANNEL_ID = 123456789012345678  # replace with your Discord channel ID
STREAMERS = ["streamer1", "streamer2"]  # replace with Twitch usernames you want to track

intents = discord.Intents.default()
client = discord.Client(intents=intents)

async def check_twitch():
    headers = {
        "Client-ID": TWITCH_CLIENT_ID,
        "Authorization": f"Bearer {TWITCH_ACCESS_TOKEN}"
    }
    while True:
        for name in STREAMERS:
            url = f"https://api.twitch.tv/helix/streams?user_login={name}"
            r = requests.get(url, headers=headers).json()
            if r["data"]:
                stream = r["data"][0]
                title = stream["title"]
                game = stream["game_name"]
                link = f"https://twitch.tv/{name}"
                channel = client.get_channel(CHANNEL_ID)
                await channel.send(f"🎮 **{name}** is now live playing *{game}*!\n{title}\n{link}")
        await asyncio.sleep(60)  # check every 60 seconds

@client.event
async def on_ready():
    print(f"✅ Bot logged in as {client.user}")
    await check_twitch()

client.run(TOKEN)
