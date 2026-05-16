from datetime import datetime

from app.database.models import async_session
from app.database.models import User, Request
from sqlalchemy import select, update


# Декоратор для создания асинхронных сессий
def connection(func):
    async def inner(*args, **kwargs):
        async with async_session() as session:
            return await func(session, *args, **kwargs)

    return inner


#################### User ####################
@connection
async def set_user(
    session, 
    telegram_user_id: int,
    registration_date: datetime,
    requests_count: int,
) -> None:
    
    result = await session.execute(
        select(User)
        .where(User.telegram_user_id == telegram_user_id)
    )
    user_data = result.scalar_one_or_none()
    
    if not user_data:
        session.add(
            User(
                telegram_user_id=telegram_user_id,
                registration_date=registration_date,
                requests_count=requests_count
            )
        )
        await session.commit()
        

@connection
async def user_send_request(
    session, 
    telegram_user_id: int,
    requests_count: int
) -> None:
    await session.execute(
        update(User)
        .where(User.telegram_user_id == telegram_user_id)
        .values(  
            requests_count=User.requests_count+requests_count
        )
    )
    await session.commit()


#################### Request ####################
@connection
async def set_request(
    session, 
    telegram_user_id: int,
    request_text: str,
    request_answer: str,
    request_rating: int,
    request_comment: str,
    tokens_count: int
) -> None:
    session.add(
        Request(
            telegram_user_id=telegram_user_id,
            request_text=request_text,
            request_answer=request_answer,
            request_rating=request_rating,
            request_comment=request_comment,
            tokens_count=tokens_count
        )
    )
    await session.commit()
