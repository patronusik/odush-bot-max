from config import (
    TEXT_WELCOME, TEXT_NOT_SUBSCRIBED, TEXT_ABOUT, TEXT_ADDRESSES,
    TEXT_PAID_SERVICES, TEXT_FAQ_MENU, TEXT_FAQ_AGE, TEXT_FAQ_PROGRAMS,
    TEXT_FAQ_SPORTS, TEXT_FAQ_DIRECTIONS, TEXT_CONTACTS, TEXT_SPORTS_MENU,
    SITE_URL,
)
from keyboards import (
    main_menu_kb, back_to_menu_kb, subscribe_kb,
    faq_kb, back_to_faq_kb,
    sports_menu_kb, back_to_sports_kb,
)
from maxbot.types import InlineKeyboardMarkup, InlineKeyboardButton
from handlers.start import is_user_subscribed

# Тексты по каждому виду спорта (выводятся по кнопкам)
SPORTS_TEXTS = {
    "sport_athletics": (
        "🏃 **Лёгкая атлетика**\n\n"
        "**Возраст приема:** с 9 лет\n"
        "**Программа:** дополнительная образовательная программа спортивной подготовки "
        "по виду спорта «лёгкая атлетика»\n\n"
        "**Место тренировок:**\n"
        "• РЦСП «Волгарь» (центральный стадион), г. Астрахань, ул. Латышева, д. 3\n"
        "• ГКУ ДО АО «ОСШ», г. Астрахань, ул. Наташи Качуевской, д. 20"
    ),
    "sport_chess": (
        "♟️ **Шахматы**\n\n"
        "**Возраст приема:** с 6 лет\n"
        "**Программа:** дополнительная образовательная программа спортивной подготовки "
        "по виду спорта «шахматы»\n\n"
        "**Место тренировок:**\n"
        "РЦСП «Звездный», г. Астрахань, ул. Николая Островского, д. 147, 3 этаж"
    ),
    "sport_table_tennis": (
        "🏓 **Настольный теннис**\n\n"
        "**Возраст приема:** с 7 лет\n"
        "**Программа:** дополнительная образовательная программа спортивной подготовки "
        "по виду спорта «настольный теннис»\n\n"
        "**Место тренировок:**\n"
        "РЦСП «Звездный», г. Астрахань, ул. Николая Островского, д. 147"
    ),
    "sport_shooting": (
        "🎯 **Пулевая стрельба**\n\n"
        "**Возраст приема:** с 9 лет\n"
        "**Программа:** дополнительная образовательная программа спортивной подготовки "
        "по виду спорта «пулевая стрельба»\n\n"
        "**Место тренировок:**\n"
        "Тир ДОСААФ, г. Астрахань, ул. Набережная Приволжского Затона, д. 14, литер А"
    ),
    "sport_sambo": (
        "🤼 **Самбо**\n\n"
        "**Возраст приема:** с 8 лет\n"
        "**Программа:** дополнительная образовательная программа спортивной подготовки "
        "по виду спорта «самбо»\n\n"
        "**Место тренировок:**\n"
        "• ГБУ АО «РЦСП», ул. Бера, 47а\n"
        "• ГКУ ДО АО «ОСШ», г. Астрахань, ул. Наташи Качуевской, д. 20"
    ),
    "sport_basketball": (
        "🏀 **Баскетбол**\n\n"
        "**Возраст приема:** с 8 лет\n"
        "**Программа:** дополнительная общеразвивающая программа "
        "по виду спорта «баскетбол»\n\n"
        "**Место тренировок:**\n"
        "ГАУ АО «ЦРСИ», г. Астрахань, ул. Михаила Луконина, 6а"
    ),
    "sport_deaf": (
        "👂 **Спорт глухих**\n\n"
        "**Возраст приема:** с 10 лет\n"
        "**Программа:** дополнительная образовательная программа спортивной подготовки "
        "по виду спорта «спорт глухих», дисциплина «греко-римская борьба»\n\n"
        "**Место тренировок:**\n"
        "ГКУ ДО АО «ОСШ», г. Астрахань, ул. Наташи Качуевской, д. 20"
    ),
    "sport_blind": (
        "👁️ **Спорт слепых**\n\n"
        "**Возраст приема:** с 13 лет\n"
        "**Программа:** дополнительная образовательная программа спортивной подготовки "
        "по виду спорта «спорт слепых», дисциплина «шахматы»\n\n"
        "**Место тренировок:** уточняется в справочной учреждения"
    ),
}


def register(dp, bot):

    @dp.callback()
    async def on_callback(cb):
        print(f"CALLBACK: payload={cb.payload}", flush=True)

        user_id = None
        if hasattr(cb, "user") and cb.user is not None:
            user_id = getattr(cb.user, "id", None) or (
                cb.user.get("user_id") if isinstance(cb.user, dict) else None
            )
        if user_id is None:
            user_id = getattr(cb, "user_id", None)

        callback_id = getattr(cb, "callback_id", None)
        if callback_id:
            try:
                await bot.answer_callback(callback_id=callback_id, notification="")
            except Exception as e:
                print(f"ANSWER_CALLBACK FAILED: {e}", flush=True)

        payload = cb.payload

        async def show(text, keyboard):
            await bot.send_message(
                user_id=user_id, text=text,
                reply_markup=keyboard, format="markdown"
            )

        # --- ПОДПИСКА ---
        if payload == "check_sub":
            if await is_user_subscribed(user_id):
                await show(TEXT_WELCOME, main_menu_kb)
            else:
                await bot.send_message(
                    user_id=user_id, text=TEXT_NOT_SUBSCRIBED,
                    reply_markup=subscribe_kb
                )
            return

        if payload == "back_to_menu":
            await show(TEXT_WELCOME, main_menu_kb)
            return

        if not await is_user_subscribed(user_id):
            await bot.send_message(
                user_id=user_id, text=TEXT_NOT_SUBSCRIBED,
                reply_markup=subscribe_kb
            )
            return

        # --- ОБ УЧРЕЖДЕНИИ ---
        if payload == "about":
            kb = InlineKeyboardMarkup(inline_keyboard=[
                [InlineKeyboardButton(text="🌐 Перейти на сайт", url=SITE_URL)],
                [InlineKeyboardButton(text="🏠 На главную", callback_data="back_to_menu")],
            ])
            await bot.send_message(user_id=user_id, text=TEXT_ABOUT,
                                   reply_markup=kb, format="markdown")

        # --- АДРЕСА ---
        elif payload == "addresses":
            await show(TEXT_ADDRESSES, back_to_menu_kb)

        # --- ПЛАТНЫЕ УСЛУГИ (текст + ссылка) ---
        elif payload == "paid_services":
            kb = InlineKeyboardMarkup(inline_keyboard=[
                [InlineKeyboardButton(text="🌐 Открыть прейскурант", url=PRICE_URL)],
                [InlineKeyboardButton(text="🏠 На главную", callback_data="back_to_menu")],
            ])
            await bot.send_message(user_id=user_id, text=TEXT_PAID_SERVICES,
                                   reply_markup=kb, format="markdown")

        # --- FAQ ---
        elif payload == "faq_menu":
            await show(TEXT_FAQ_MENU, faq_kb)
        elif payload == "faq_age":
            await show(TEXT_FAQ_AGE, back_to_faq_kb)
        elif payload == "faq_programs":
            await show(TEXT_FAQ_PROGRAMS, back_to_faq_kb)
        elif payload == "faq_sports":
            await show(TEXT_FAQ_SPORTS, back_to_faq_kb)
        elif payload == "faq_directions":
            await show(TEXT_FAQ_DIRECTIONS, back_to_faq_kb)

        # --- ВИДЫ СПОРТА (подменю) ---
        elif payload == "sports_menu":
            await show(TEXT_SPORTS_MENU, sports_menu_kb)
        elif payload in SPORTS_TEXTS:
            await show(SPORTS_TEXTS[payload], back_to_sports_kb)

        # --- КОНТАКТЫ ---
        elif payload == "contacts":
            await show(TEXT_CONTACTS, back_to_menu_kb)

        else:
            print(f"UNHANDLED PAYLOAD: {payload}", flush=True)
