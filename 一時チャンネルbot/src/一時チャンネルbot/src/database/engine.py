from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from src.config import settings


# 非同期SQLiteエンジン
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=False,
)


# セッションファクトリ
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    autoflush=False,
    expire_on_commit=False,
)


async def get_session():
    """
    DBセッション取得
    """

    async with AsyncSessionLocal() as session:
        yield session