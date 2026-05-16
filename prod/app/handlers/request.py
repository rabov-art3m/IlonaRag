from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.enums import ChatAction
from aiogram.fsm.context import FSMContext

from app.states import UserRequest

import app.keyboards as kb
import app.database.requests as rq

from app.utils.raptor import raptor_pipeline


router_request = Router()


@router_request.message(F.text == "Нужна помощь")
async def ask_question(message: Message, state: FSMContext):
    await message.bot.send_chat_action(
        chat_id=message.from_user.id, 
        action=ChatAction.TYPING
    )
    await message.answer(
        text="Хотите получить от Илоны действительно полезный совет? Давайте оформим ваш запрос так, чтобы он сиял ясностью и точностью.\n\n"
        "❌ Пример плохого вопроса:\n"
        "«Кто такой бизнесмен?»\n\n"
        "✅ Пример хорошего вопроса:\n"
        "«Кто такой бизнесмен и что входит в его деятельность? Какова его роль в экономике? Какие навыки и качества помогут управлять бизнесом успешно? Какие риски и вызовы стоят перед предпринимателем, и как их преодолеть?»\n\n"
        "Секрет успеха: Хорошо сформулированный вопрос позволяет Илоне дать ответ, который будет глубоким, развернутым и идеально подойдёт именно под вашу ситуацию.\n\n"
        "Так что берите пример с хороших вопросов, раскрывайте детали, и Илона превратит ваши запросы в настоящие бриллианты идей. 💎"
    )
    await state.set_state(UserRequest.user_request)


@router_request.message(UserRequest.user_request)
async def get_model_answer(message: Message, state: FSMContext):
    await message.bot.send_chat_action(
        chat_id=message.from_user.id, 
        action=ChatAction.TYPING
    )
    model_answer = await raptor_pipeline(message.text)
    await message.answer(
        text=model_answer["answer"]
    )
    
    await state.update_data(user_request=message.text)
    await state.update_data(model_answer=model_answer["answer"])
    await state.update_data(model_tokens=model_answer["tokens_used"])
    
    await message.answer(
        text="Оцените ответ на вопрос 📊",
        reply_markup=kb.rate_answer
    )
    await state.set_state(UserRequest.user_rating)


@router_request.callback_query(UserRequest.user_rating)
async def get_user_rating(callback: CallbackQuery, state: FSMContext):
    await callback.bot.send_chat_action(
        chat_id=callback.from_user.id, 
        action=ChatAction.TYPING
    )
    await callback.answer()

    user_rating = int(callback.data.split("_")[1])
    await state.update_data(user_rating=user_rating)
    
    if user_rating in [0, 3, 4]:
        await callback.message.answer(
            text="Оценка сохранена! ⭐️",
            reply_markup=kb.main
        )
        await state.update_data(user_feedback="-")
        
        data = await state.get_data()
        await rq.user_send_request(
            telegram_user_id=callback.from_user.id,
            requests_count=1
        )
        await rq.set_request(
            telegram_user_id=callback.from_user.id,
            request_text=data["user_request"],
            request_answer=data["model_answer"],
            request_rating=int(data["user_rating"]),
            request_comment=data["user_feedback"],
            tokens_count=data["model_tokens"]
        )
        
    elif user_rating in [1, 2]:
        await callback.message.answer(
            text="Ох, как же жаль, что Илона не смогла помочь с вашим вопросом! 😔\n"
            "Поделитесь, что именно Вам не понравилось в ответе?" 
        )
        await state.set_state(UserRequest.user_feedback)


@router_request.message(UserRequest.user_feedback)
async def get_user_feedback(message: Message, state: FSMContext):
    await message.bot.send_chat_action(
        chat_id=message.from_user.id, 
        action=ChatAction.TYPING
    )
    await state.update_data(user_feedback=message.text)
    data = await state.get_data()
    await rq.user_send_request(
        telegram_user_id=message.from_user.id,
        requests_count=1
    )
    await rq.set_request(
        telegram_user_id=message.from_user.id,
        request_text=data["user_request"],
        request_answer=data["model_answer"],
        request_rating=int(data["user_rating"]),
        request_comment=data["user_feedback"],
        tokens_count=data["model_tokens"]
    )
    await message.answer(
        text="Благодарим за Ваш отзыв! ⭐️ Даже самые продвинутые эксперты иногда сталкиваются с ситуациями, когда нужен дополнительный ресурс.",
        reply_markup=kb.main

    )
