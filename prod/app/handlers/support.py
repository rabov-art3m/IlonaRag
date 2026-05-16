from aiogram import Router, F
from aiogram.types import Message
from aiogram.enums import ChatAction
from aiogram.fsm.context import FSMContext
import app.keyboards as kb

router_support = Router()


@router_support.message(F.text == "Техподдержка")
async def support(message: Message, state: FSMContext):
    await message.bot.send_chat_action(
        chat_id=message.from_user.id, 
        action=ChatAction.TYPING
    )
    await message.answer(
        text="Мы искренне верим, что наш проект сделает ваш путь предпринимателя легче, а вопросы — яснее. Спасибо, что доверяете нам! И помните: даже если ответ не найден сразу, он обязательно найдётся. 💡\n\n"
        "Ваши идеи заслуживают внимания, а вы — только лучших решений. ❤️\n\n"
        "👉 [Перейти в техподдержку]()",
        parse_mode="Markdown",
        reply_markup=kb.main
    )
    await state.clear()
