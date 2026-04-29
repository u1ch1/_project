from aiogram import Router, F, types
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder
from select import select
from sqlalchemy.ext.asyncio import AsyncSession

from database.models import Service, Master

router = Router()


@router.message(Command("cabinet"))
async def show_master_menu(message: types.Message):
    # Создаем "строителя" кнопок
    builder = InlineKeyboardBuilder()

    # Добавляем кнопки построчно (row)
    builder.row(types.InlineKeyboardButton(
        text="📝 Мои услуги",
        callback_data="view_services")  # Это ID действия, который придет в код
    )
    builder.row(types.InlineKeyboardButton(
        text="➕ Добавить услугу",
        callback_data="add_service")
    )
    builder.row(types.InlineKeyboardButton(
        text="📊 Статистика",
        callback_data="show_stats")
    )

    await message.answer(
        "💼 **Личный кабинет мастера**\nВыберите действие:",
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )

@router.callback_query(F.data == "view_services")
async def process_view_services(callback: types.CallbackQuery, db: AsyncSession):
    # 1. Запрашиваем услуги из базы (используем твою новую модель Master)
    query = select(Service).join(Master).where(Master.tg_id == callback.from_user.id)
    result = await db.execute(query)
    services = result.scalars().all()

    if not services:
        text = "У вас пока нет добавленных услуг. Начните с создания первой!"
    else:
        text = "Ваши услуги:\n" + "\n".join([f"• {s.title} ({s.price}₽)" for s in services])

    # 2. РЕДАКТИРУЕМ текущее сообщение (вместо отправки нового)
    await callback.message.edit_text(
        text,
        reply_markup=back_to_menu_keyboard()  # Функция, возвращающая кнопку "Назад"
    )

    # 3. ОБЯЗАТЕЛЬНО: отвечаем на коллбэк, чтобы убрать "часики" на кнопке
    await callback.answer()