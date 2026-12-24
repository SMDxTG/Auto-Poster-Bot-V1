import asyncio
from aiohttp import web
from logger import LOGGER
from pyrogram import idle
from client import Bot, Config
from plugins.route import web_server

async def main():
    await Bot.start()
    bot_info = await Bot.get_me()
    LOGGER.info(f"Bot started as {bot_info.first_name} (@{bot_info.username})")

    # Web Server
    server = web.AppRunner(await web_server())
    await server.setup()
    await web.TCPSite(server, Config.BIND_ADDRESS, Config.PORT).start()
    LOGGER.info(f"Web Server Started at http://{Config.BIND_ADDRESS}:{Config.PORT}")

    await Bot.idle()

    await Bot.stop()
    LOGGER.info("Bot stopped.")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except ImportError:
        LOGGER.error("Asyncio is not available.")
        exit(1)