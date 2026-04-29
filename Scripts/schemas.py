from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# 1. Настройка CORS (ОБЯЗАТЕЛЬНО)
# Без этого браузер заблокирует запросы от твоего React-приложения
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://caliber-amendable-economic.ngrok-free.dev"], # В продакшене замени на конкретный адрес своего сайта
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. Модель данных (что мы ждем от фронтенда)
class BookingRequest(BaseModel):
    date: str
    name: str
    phone: str

@app.post("/api/bookings")
async def create_booking(booking: BookingRequest):



    print(f"Пришла запись: {booking.name} на {booking.date}")

    # Здесь будет твоя логика сохранения в базу PostgreSQL
    # Пример: await db.save(booking)

    return {"status": "ok", "message": "Запись создана"}