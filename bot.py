import asyncio
from aiogram import Bot, Dispatcher, executor, types

BOT_TOKEN = "8295349622:AAHBlMXFFDQxhJIkmfnetkY2eCI2vYbNm9g"

CERTIFICATE_PDF_PATH = "certificate.pdf"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)


@dp.message_handler(commands=["start"])
async def start(message: types.Message):
    keyboard = types.InlineKeyboardMarkup()
    keyboard.add(types.InlineKeyboardButton("🚦 НА СТАРТ", callback_data="stage_1"))

    text = (
        "🏁 *Стартовая решётка*\n\n"
        "Мария, сегодня ты не просто участник.\n"
        "Сегодня ты — *мой любимый пилот* ❤️\n\n"
        "Впереди трасса из 5 этапов.\n"
        "Немного драйва.\n"
        "Немного игры.\n"
        "И один очень важный финиш.\n\n"
        "Готова начать?"
    )

    await message.answer(text, parse_mode="Markdown", reply_markup=keyboard)


@dp.callback_query_handler(lambda c: c.data == "stage_1")
async def stage_reaction(callback: types.CallbackQuery):
    await callback.message.edit_text(
        "⏱ *ЭТАП 1 — РЕАКЦИЯ*\n\n"
        "В гонке важен момент.\n"
        "Иногда — всего одна секунда.\n\n"
        "Когда загорится зелёный —\n"
        "действуй."
    , parse_mode="Markdown")

    await asyncio.sleep(3)

    keyboard = types.InlineKeyboardMarkup()
    keyboard.add(types.InlineKeyboardButton("🟢 ЖМИ!", callback_data="stage_2"))

    await callback.message.answer("🟢 *СТАРТ!* 💚", parse_mode="Markdown", reply_markup=keyboard)


@dp.callback_query_handler(lambda c: c.data == "stage_2")
async def stage_path(callback: types.CallbackQuery):
    keyboard = types.InlineKeyboardMarkup(row_width=2)
    keyboard.add(
        types.InlineKeyboardButton("🟥 Смело", callback_data="stage_3"),
        types.InlineKeyboardButton("🟦 Спокойно и точно", callback_data="stage_3")
    )

    await callback.message.edit_text(
        "🌀 *ЭТАП 2 — ТРАЕКТОРИЯ*\n\n"
        "На трассе, как и в жизни,\n"
        "есть разные пути.\n\n"
        "Какой выбираешь ты?"
    , parse_mode="Markdown", reply_markup=keyboard)


@dp.callback_query_handler(lambda c: c.data == "stage_3")
async def stage_personal(callback: types.CallbackQuery):
    keyboard = types.InlineKeyboardMarkup(row_width=2)
    keyboard.add(
        types.InlineKeyboardButton("🔥 Адреналин", callback_data="stage_4"),
        types.InlineKeyboardButton("❤️ Эмоции", callback_data="stage_4"),
        types.InlineKeyboardButton("🏆 Победа", callback_data="stage_4"),
        types.InlineKeyboardButton("😌 Удовольствие", callback_data="stage_4"),
    )

    await callback.message.edit_text(
        "👩‍🚀 *ЭТАП 3 — ХАРАКТЕР*\n\n"
        "Скорость — это не только про газ.\n"
        "Это ещё и про чувства.\n\n"
        "Что для тебя важнее всего?"
    , parse_mode="Markdown", reply_markup=keyboard)


@dp.callback_query_handler(lambda c: c.data == "stage_4")
async def stage_team(callback: types.CallbackQuery):
    keyboard = types.InlineKeyboardMarkup()
    keyboard.add(types.InlineKeyboardButton("🤍 Я чувствую поддержку", callback_data="finish"))

    await callback.message.edit_text(
        "🤍 *ЭТАП 4 — ПОДДЕРЖКА*\n\n"
        "Самые быстрые пилоты\n"
        "всегда чувствуют,\n"
        "что за них болеют.\n\n"
        "Иногда это решает всё."
    , parse_mode="Markdown", reply_markup=keyboard)


@dp.callback_query_handler(lambda c: c.data == "finish")
async def finish(callback: types.CallbackQuery):
    await callback.message.edit_text(
        "🏁 *ФИНИШ*\n\n"
        "Мария,\n"
        "ты прошла эту трассу идеально.\n\n"
        "С драйвом.\n"
        "С улыбкой.\n"
        "И так, как умеешь только ты.\n\n"
        "И у меня для тебя\n"
        "главный приз 💫"
    , parse_mode="Markdown")

    await asyncio.sleep(1)

    with open(CERTIFICATE_PDF_PATH, "rb") as file:
        await callback.message.answer_document(
            file,
            caption="🎁 Твой сертификат на заезд 🏎❤️"
        )


if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
