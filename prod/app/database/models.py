import os
from dotenv import load_dotenv

from sqlalchemy import ForeignKey, BigInteger, Date, Text, MetaData
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.ext.asyncio import AsyncAttrs, async_sessionmaker, create_async_engine


load_dotenv()
debug = os.getenv("DEBUG")

if not debug:
    url = os.getenv("DB_URL")
    echo = False
else:
    url = os.getenv("DB_URL_TEST")
    echo = True

engine = create_async_engine(
    url=url, 
    echo=echo, 
    pool_pre_ping=True
)
async_session = async_sessionmaker(engine)

metadata = MetaData(schema="public")
Base = declarative_base(metadata=metadata)

class Base(AsyncAttrs, DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users" 
    
    telegram_user_id = mapped_column(BigInteger, primary_key=True)
    registration_date = mapped_column(Date)
    requests_count: Mapped[int] = mapped_column()
    

class Request(Base):
    __tablename__ = "requests" 
    
    request_id = mapped_column(BigInteger, primary_key=True)
    telegram_user_id = mapped_column(ForeignKey("users.telegram_user_id"))
    request_text: Mapped[str] = mapped_column(Text)
    request_answer: Mapped[str] = mapped_column(Text)
    request_rating: Mapped[int] = mapped_column()
    request_comment = mapped_column(Text)
    tokens_count: Mapped[int] = mapped_column()


async def db_main():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
