from maxbot.types import InlineKeyboardMarkup, InlineKeyboardButton
from config import CHANNEL_URL, SITE_URL, PRICE_URL, APPEAL_URL

# --- ПРОВЕРКА ПОДПИСКИ ---
subscribe_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="📢 Открыть канал", url=CHANNEL_URL)],
    [InlineKeyboardButton(text="✅ Я подписан", callback_data="check_sub")]
])

# --- ГЛАВНОЕ МЕНЮ ---
main_menu_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="🏢 Об учреждении", callback_data="about")],
    [InlineKeyboardButton(text="📍 Адреса учреждения", callback_data="addresses")],
    [InlineKeyboardButton(text="🏅 Виды спорта", callback_data="sports_menu")],
    [InlineKeyboardButton(text="💳 Платные услуги", url=PRICE_URL)],
    [InlineKeyboardButton(text="❓ Часто задаваемые вопросы", callback_data="faq_menu")],
    [InlineKeyboardButton(text="📞 Справочная информация", callback_data="contacts")],
    [InlineKeyboardButton(text="🌐 Официальный сайт", url=SITE_URL)],
    [InlineKeyboardButton(text="💬 Обращения граждан", url=APPEAL_URL)],
])

back_to_menu_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="🏠 На главную", callback_data="back_to_menu")]
])

# --- FAQ ---
faq_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="🎂 Возраст приема", callback_data="faq_age")],
    [InlineKeyboardButton(text="📚 Программы", callback_data="faq_programs")],
    [InlineKeyboardButton(text="🏅 Виды спорта", callback_data="faq_sports")],
    [InlineKeyboardButton(text="🎯 Направления", callback_data="faq_directions")],
    [InlineKeyboardButton(text="🏠 На главную", callback_data="back_to_menu")],
])

back_to_faq_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="⬅️ Назад к вопросам", callback_data="faq_menu")],
    [InlineKeyboardButton(text="🏠 На главную", callback_data="back_to_menu")],
])

# --- ВИДЫ СПОРТА (подменю) ---
sports_menu_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="🏃 Лёгкая атлетика", callback_data="sport_athletics")],
    [InlineKeyboardButton(text="♟️ Шахматы", callback_data="sport_chess")],
    [InlineKeyboardButton(text="🏓 Настольный теннис", callback_data="sport_table_tennis")],
    [InlineKeyboardButton(text="🎯 Пулевая стрельба", callback_data="sport_shooting")],
    [InlineKeyboardButton(text="🤼 Самбо", callback_data="sport_sambo")],
    [InlineKeyboardButton(text="🏀 Баскетбол", callback_data="sport_basketball")],
    [InlineKeyboardButton(text="👂 Спорт глухих", callback_data="sport_deaf")],
    [InlineKeyboardButton(text="👁️ Спорт слепых", callback_data="sport_blind")],
    [InlineKeyboardButton(text="🏠 На главную", callback_data="back_to_menu")],
])

back_to_sports_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="⬅️ Назад к видам спорта", callback_data="sports_menu")],
    [InlineKeyboardButton(text="🏠 На главную", callback_data="back_to_menu")],
])
