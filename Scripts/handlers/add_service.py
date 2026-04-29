from aiogram import Router, F, types
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from sqlalchemy import select

from database.db import async_session
from database.models import Master, Service

# Инициализируем роутер для этого файла
router = Router()

# Класс состояний для конкретно этого процесса
class AddService(StatesGroup):
    name = State()
    price = State()

# Шаг 1: Реакция на кнопку "Добавить услугу"
@router.callback_query(F.data == "add_service")
async def start_add_service(callback: types.CallbackQuery, state: FSMContext):
    await state.set_state(AddService.name)
    await callback.message.answer("Введите название услуги (например, 'Мужская стрижка'):")
    await callback.answer()

# Шаг 2: Ловим текст (название) и просим цену
@router.message(AddService.name)
async def add_service_name(message: types.Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(AddService.price)
    await message.answer(f"Отлично: **{message.text}**. Теперь введите стоимость (только цифры):")

# Шаг 3: Ловим цифры (цену) и сохраняем в базу
@router.message(AddService.price)
async def add_service_price(message: types.Message, state: FSMContext):
    if not message.text.isdigit():
        return await message.answer("Пожалуйста, введите число (только цифры).")

    data = await state.get_data()
    service_name = data['name']
    service_price = int(message.text)

    async with async_session() as session:
        master_query = select(Master).where(Master.tg_id == message.from_user.id)
        master = (await session.execute(master_query)).scalar()

        new_service = Service(
            title=service_name,
            price=service_price,
            master_id=master.id
        )
        session.add(new_service)
        await session.commit()

    # Сбрасываем состояние, чтобы бот перестал ждать от нас цену
    await state.clear()
    await message.answer(f"✅ Услуга '{service_name}' ({service_price}₽) успешно добавлена!")