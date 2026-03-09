import asyncio
import random
from aiogram import Bot, Dispatcher
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import Command
from aiogram.fsm.storage.memory import MemoryStorage

TOKEN = "8211924102:AAF_kowaDlwrFN7rsvvoM72atVPYAR4LJDI"

bot = Bot(token=TOKEN)
dp = Dispatcher(storage=MemoryStorage())

random_phrases = [
    "Хм, я не совсем понимаю. Попробуйте использовать кнопки.",
    "Кажется, вы сбились с пути. Кнопки внизу помогут вам вернуться.",
    "Не уверен, что понял ваш запрос. Воспользуйтесь, пожалуйста, меню.",
    "Для навигации, пожалуйста, используйте предложенные кнопки.",
    "Я — всего лишь бот, и понимаю только команды с кнопок.",
    "Похоже, что-то пошло не так. Попробуйте нажать на одну из кнопок."
]
students = [
    "Иванов Иван", "Петров Петр", "Сидоров Алексей", "Смирнова Анна",
    "Кузнецова Мария", "Попов Дмитрий", "Васильев Андрей", "Новикова Ольга",
    "Федоров Максим", "Морозова Елена", "Волков Артем", "Алексеева Дарья",
    "Лебедев Кирилл", "Семенова Виктория", "Егоров Никита", "Павлова София",
    "Козлов Роман", "Степанова Алина", "Николаев Тимофей", "Орлова Полина",
    "Макаров Денис", "Захарова Ксения", "Белов Владислав", "Громова Яна",
    "Тарасов Илья", "Баранова Вероника", "Комаров Арсений", "Киселева Диана",
    "Соловьев Матвей"
]

selected_student = {}
user_today = {} 

def main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="👤 Выбрать себя")],
            [KeyboardButton(text="📊 Показать список")]
        ],
        resize_keyboard=True
    )

def students_keyboard():
    buttons = [[KeyboardButton(text=student)] for student in students]
    buttons.append([KeyboardButton(text="🔙 Назад")])
    return ReplyKeyboardMarkup(
        keyboard=buttons,
        resize_keyboard=True
    )

def meal_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🍽 Питание за 10 ₽")],
            [KeyboardButton(text="🍽 Питание за 100 ₽")],
            [KeyboardButton(text="❌ Не питаюсь")],
            [KeyboardButton(text="🔙 Назад")]
        ],
        resize_keyboard=True
    )


@dp.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "Добро пожаловать! Выберите действие:",
        reply_markup=main_menu()
    )


@dp.message()
async def handle_message(message: Message):
    user_id = message.from_user.id
    text = message.text


    if text == "👤 Выбрать себя":
        await message.answer(
            "Выберите себя из списка:",
            reply_markup=students_keyboard()
        )
        return

    if text == "📊 Показать список":
        if not user_today:
            await message.answer("Сегодня ещё никто не отметился.")
            return

        result = "📋 Список на сегодня:\n\n"
        for student, meal in user_today.items():
            result += f"{student} — {meal}\n"

        await message.answer(result)
        return


    if text == "🔙 Назад":
        await message.answer(
            "Главное меню:",
            reply_markup=main_menu()
        )
        return


    if text in students:
        selected_student[user_id] = text
        await message.answer(
            f"Вы выбрали: {text}\nВыберите тип питания:",
            reply_markup=meal_keyboard()
        )
        return


    if text in ["🍽 Питание за 10 ₽", "🍽 Питание за 100 ₽", "❌ Не питаюсь"]:
        if user_id not in selected_student:
            await message.answer("Сначала выберите себя.")
            return

        student = selected_student[user_id]

        if text == "❌ Не питаюсь":
            user_today[student] = "Не питается"
        else:
            user_today[student] = text.replace("🍽 ", "")

        await message.answer(
            f"✅ {student}: {user_today[student]}",
            reply_markup=main_menu()
        )
        return

    await message.answer(random.choice(random_phrases))


async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
