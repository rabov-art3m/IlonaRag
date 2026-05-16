from datetime import datetime

from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.enums import ChatAction
from aiogram.fsm.context import FSMContext

import app.keyboards as kb
import app.database.requests as rq


router_start = Router()


@router_start.message(CommandStart())
async def start(message: Message, state: FSMContext):
    await rq.set_user(
        telegram_user_id=message.from_user.id,
        registration_date=datetime.today(),
        requests_count=0
    )
    await message.bot.send_chat_action(
        chat_id=message.from_user.id, 
        action=ChatAction.TYPING
    )
    await message.answer(
        text=f"Добро пожаловать в мир вдохновения и практических решений! ✨\n\n"
            "Илона — это не просто эксперт в венчурном бизнесе. Это ваша умная подруга, которая знает, как превратить идеи в успешные проекты. Она умело сочетает чёткие советы с лёгкими шутками, мотивирующими историями и немного магии.\n\n"
            "Наша цель — помочь предпринимателям раскрыть их потенциал, пройти через все этапы бизнеса и не потерять себя в процессе. Илона знает, как сложно быть в центре решений, поэтому она всегда рядом: чтобы подсказать, направить и напомнить, что даже в самой душной ситуации всегда есть место для юмора и уверенности.\n\n"
            "Заходите, задавайте вопросы и найдите поддержку там, где сочетаются знание, душа и искромётный юмор.",
        parse_mode="Markdown",
        reply_markup=kb.main
    )
    await state.clear()
