import asyncio
from client import Bot
from logger import LOGGER

async def main():
    await Bot.start()
    bot_info = await Bot.get_me()
    LOGGER.info(f"Bot started as {bot_info.first_name} (@{bot_info.username})")

    await Bot.idle()

    await Bot.stop()
    LOGGER.info("Bot stopped.")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except ImportError:
        LOGGER.error("Asyncio is not available.")
        exit(1)