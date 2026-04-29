from aiogram import Router, types
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.types.web_app_info import WebAppInfo

router = Router()

@router.message(CommandStart())
async def cmd_start(message: types.Message):
    # ВАЖНО: Вставь сюда свою ссылку из Ngrok (обязательно с https://)
    web_app_url = "https://caliber-amendable-economic.ngrok-free.dev"

    # Создаем кнопку с типом web_app
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📱 Открыть приложение",
                    web_app=WebAppInfo(url=web_app_url)
                )
            ]
        ]
    )

    await message.answer(
        "Добро пожаловать в систему онлайн-записи!\nНажмите кнопку ниже, чтобы выбрать время.",
        reply_markup=keyboard
    )