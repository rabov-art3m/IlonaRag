from aiogram.fsm.state import StatesGroup, State


class UserRequest(StatesGroup):
    user_request = State()
    model_answer = State()
    model_tokens = State()
    user_rating = State()
    user_feedback = State()
