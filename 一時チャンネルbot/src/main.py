import asyncio

from src.bot import EphemeralVCBot
from src.config import settings
from src.database.engine import engine
from src.database.models import Base


async def main():

    async with engine.begin() as conn:
        await conn.run_sync(
            Base.metadata.create_all
        )

    bot = EphemeralVCBot()

    async with bot:
        await bot.start(
            settings.DISCORD_TOKEN
        )


if __name__ == "__main__":
    asyncio.run(main())