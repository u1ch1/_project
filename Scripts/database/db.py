from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

from Scripts.database.models import Base

# Замени на свои данные от Postgres
DATABASE_URL = "postgresql+asyncpg://postgres:zazaman321@localhost:5432/booking_db"

engine = create_async_engine(DATABASE_URL)
async_session = async_sessionmaker(engine, expire_on_commit=False)

# Функция для создания таблиц при старте
async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)