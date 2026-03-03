import asyncio
import random
import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

QUESTIONS = [
    {
        "question": "Qual linguagem foi usada para criar esse bot?",
        "options": ["Python", "JavaScript", "Paiton", "Java"],
        "answer": "A"
    },
    {
        "question": "Qual comando cria um ambiente virtual em Python?",
        "options": ["pip create virtualenv", "python -m venv env", "virtualenv env"],
        "answer": "B"
    },
    {
        "question": "Qual biblioteca é usada para criar bots no Discord com Python?",
        "options": ["discord.py", "discord.js", "discordrb", "discordgo"],
        "answer": "A"
    },
    {
        "question": "O que significa IA?",
        "options": [
            "Inteligência Artificial",
            "Internet Avançada",
            "Interface de Aplicação",
            "Inteligência Avançada"
        ],
        "answer": "A"
    }
]

LETTERS = ["A", "B", "C", "D"]

@bot.event
async def on_ready():
    print(f"Bot conectado como {bot.user}")


@bot.command()
async def quiz(ctx):

    perguntas = QUESTIONS.copy()
    random.shuffle(perguntas)

    pontos = 0

    await ctx.send(
        "🎮 **QUIZ INICIADO!**\n"
        f"Total de perguntas: {len(perguntas)}\n"
        "Responda usando: A, B, C ou D"
    )

    for i, question in enumerate(perguntas, start=1):

        text = f"\n🧠 **Pergunta {i}**\n"
        text += f"{question['question']}\n\n"

        for idx, option in enumerate(question["options"]):
            text += f"{LETTERS[idx]}) {option}\n"

        text += "\n⏳ Responda com A, B, C ou D (20 segundos)"

        await ctx.send(text)

        def check(msg):
            return (
                msg.author == ctx.author and
                msg.channel == ctx.channel and
                msg.content.upper() in LETTERS
            )

        try:
            msg = await bot.wait_for("message", timeout=20, check=check)
            user_answer = msg.content.upper()

            if user_answer == question["answer"]:
                pontos += 1
                await ctx.send("✅ Você acertou! Mandou bem 😎")
            else:
                correct_index = LETTERS.index(question["answer"])
                correct_text = question["options"][correct_index]

                await ctx.send(
                    f"❌ Errou! A resposta correta era "
                    f"**{question['answer']}) {correct_text}**"
                )

        except asyncio.TimeoutError:
            correct_index = LETTERS.index(question["answer"])
            correct_text = question["options"][correct_index]

            await ctx.send(
                f"⏰ Tempo esgotado!\n"
                f"Resposta correta: **{question['answer']}) {correct_text}**"
            )

        await asyncio.sleep(1)

    await ctx.send(
        f"🏁 **QUIZ FINALIZADO!**\n"
        f"{ctx.author.mention}, você fez **{pontos} de {len(perguntas)} pontos**!"
    )

bot.run(os.getenv("DISCORD_TOKEN"))