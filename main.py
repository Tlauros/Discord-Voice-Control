import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.voice_states = True
intents.guilds = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

ROLE_ID = "ROLE_STAFF_ID"  
VOICE_CHANNEL_ID = "VOICE_CHANNEL_ID_WHERE_MEMBER_JOIN"  
TEXT_CHANNEL_ID = "TEXT_CHANNEL_ID_WHERE_NOTICE_TO_STAFF(ROLE_ID)"

@bot.event
async def on_ready():
    print(f"✅ The - {bot.user} is ready")

@bot.event
async def on_voice_state_update(member, before, after):
    guild = member.guild
    role = guild.get_role(ROLE_ID)
    text_channel = guild.get_channel(TEXT_CHANNEL_ID)

    if after.channel and after.channel.id == VOICE_CHANNEL_ID and before.channel != after.channel:
        if role and text_channel:
            await text_channel.send(
                f"✅ {member.mention} joined voice ( **{after.channel.name}** ) - {role.mention}"
            )

bot.run("INSERT_YOUR_TOKEN")
##TDEV : https://tarokhvatan.com
