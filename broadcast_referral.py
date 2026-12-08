import asyncio
import os
from telegram import Bot

BOT_TOKEN = os.getenv("BOT_TOKEN")

TEST_USER_ID = 1693695687

MESSAGE_FR = """
❤️ Il y a quelqu'un qui te vient immédiatement à l'esprit ?

Ton crush. Ton partenaire. Ton ex. Ou simplement une personne avec qui tu te demandes encore pourquoi c'est si compliqué... 👀

🔮 Invite cette personne sur AstroVibe avec ton lien de parrainage et comparez vos profils astrologiques.

🎁 Récompenses :
⭐ +50 points pour toi
✨ +20 points pour la personne invitée

🤝 Ton lien est disponible dans « Inviter un ami ».

Qui vas-tu inviter en premier ? 🌌
"""

async def main():
    bot = Bot(BOT_TOKEN)

    await bot.send_message(
        chat_id=TEST_USER_ID,
        text=MESSAGE_FR
    )

    print("✅ Message envoyé à blackcroco")

if __name__ == "__main__":
    asyncio.run(main())
