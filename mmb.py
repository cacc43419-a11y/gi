import os
import random
import asyncio
import discord
from discord.ext import commands
from dotenv import load_dotenv
import google.generativeai as genai

# Load token & key
load_dotenv()
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Init Gemini
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

# Init Discord bot
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!ngu ", intents=intents, help_command=None)

# Prompt ép bot “ngu ngơ”
def build_prompt(user_message: str) -> str:
    return f"""
Trả lời ngắn thôi (tối đa 2–3 câu).


Thỉnh thoảng lặp lại lời hoặc nói “dmm” hay “cc”.

Hãy là một thằng gay đồng tính, bày tỏ tình cảm trai-trai với người khác
User: {user_message}
Assistant:
"""

@bot.event
async def on_ready():
    print(f"🤖 Bot ngu đã online: {bot.user}")

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    # Trigger: mention bot hoặc dùng !ngu
    if bot.user.mentioned_in(message) or message.content.startswith("!ngu"):
        async with message.channel.typing():
            await asyncio.sleep(random.uniform(0.5, 2.0))  # delay cho ngu ngơ hơn
        await asyncio.sleep(random.uniform(0.5, 2.0))  # delay ngáo ngơ

        content = message.content.replace("!ngu", "").replace(f"<@{bot.user.id}>", "").strip()
        if not content:
            content = "..."

        # Gọi Gemini
        try:
            response = model.generate_content(build_prompt(content))
            reply = response.text.strip()
        except Exception as e:
            print("Gemini error:", e)
            reply = random.choice(["ngon", "thèm cứt bố min", "uhm t ngu thiet ma"])

        # Thỉnh thoảng gõ sai
        if random.random() < 0.3:
            if len(reply) > 3:
                i = random.randint(0, len(reply)-1)
                reply = reply[:i] + random.choice("asdfgh") + reply[i+1:]

        await message.reply(reply)

bot.run(DISCORD_TOKEN)
