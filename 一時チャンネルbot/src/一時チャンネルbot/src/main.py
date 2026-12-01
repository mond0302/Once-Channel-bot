import asyncio

from src.bot import EphemeralVCBot

from src.config import settings

from src.database.engine import (
    engine,
)

from src.database.models import (
    Base,
)


async def create_tables():
    """
    DBテーブル作成
    """

    async with engine.begin() as conn:

        await conn.run_sync(
            Base.metadata.create_all
        )


async def main():

    #
    # テーブル作成
    #
    await create_tables()

    #
    # Bot生成
    #
    bot = EphemeralVCBot()

    #
    # Bot起動
    #
    async with bot:

        await bot.start(
            settings.DISCORD_TOKEN
        )


if __name__ == "__main__":

    asyncio.run(
        main()
    )