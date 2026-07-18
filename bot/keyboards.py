from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
)
from aiogram.utils.keyboard import InlineKeyboardBuilder

from bot.config import Config


def main_menu() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🤖 Об услуге"), KeyboardButton(text="⚙️ Как работает")],
            [KeyboardButton(text="🚀 Выгоды"), KeyboardButton(text="🧲 Воронка")],
            [KeyboardButton(text="❓ FAQ"), KeyboardButton(text="💰 Цены")],
            [KeyboardButton(text="📝 Оставить заявку"), KeyboardButton(text="👤 Менеджер")],
        ],
        resize_keyboard=True,
    )


def back_to_menu_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🏠 В меню", callback_data="menu")],
        ]
    )


def funnel_kb(step: int, total: int) -> InlineKeyboardMarkup:
    buttons: list[list[InlineKeyboardButton]] = []
    nav: list[InlineKeyboardButton] = []
    if step > 0:
        nav.append(InlineKeyboardButton(text="◀️ Назад", callback_data=f"funnel:{step - 1}"))
    if step < total - 1:
        nav.append(InlineKeyboardButton(text="Далее ▶️", callback_data=f"funnel:{step + 1}"))
    else:
        nav.append(InlineKeyboardButton(text="📝 Оставить заявку", callback_data="lead_start"))
    if nav:
        buttons.append(nav)
    buttons.append(
        [
            InlineKeyboardButton(text="💰 Смотреть цены", callback_data="prices"),
            InlineKeyboardButton(text="🏠 В меню", callback_data="menu"),
        ]
    )
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def faq_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="Безопасность аккаунта", callback_data="faq_safe")
    builder.button(text="Отличие от обычных комментов", callback_data="faq_diff")
    builder.button(text="Подходящие ниши", callback_data="faq_niche")
    builder.button(text="Сроки результата", callback_data="faq_result")
    builder.button(text="Что нужно для старта", callback_data="faq_need")
    builder.button(text="🏠 В меню", callback_data="menu")
    builder.adjust(1)
    return builder.as_markup()


def pricing_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="📝 Оставить заявку", callback_data="lead_start")],
            [InlineKeyboardButton(text="🧲 Как работает воронка", callback_data="funnel:0")],
            [InlineKeyboardButton(text="🏠 В меню", callback_data="menu")],
        ]
    )


def about_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="⚙️ Как это работает", callback_data="how")],
            [InlineKeyboardButton(text="🧲 Воронка продаж", callback_data="funnel:0")],
            [InlineKeyboardButton(text="💰 Цены", callback_data="prices")],
            [InlineKeyboardButton(text="🏠 В меню", callback_data="menu")],
        ]
    )


def manager_kb(config: Config) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="💬 Написать менеджеру",
                    url=f"https://t.me/{config.manager_username}",
                )
            ],
            [InlineKeyboardButton(text="📝 Оставить заявку в боте", callback_data="lead_start")],
            [InlineKeyboardButton(text="🏠 В меню", callback_data="menu")],
        ]
    )


def cancel_lead_kb() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="❌ Отменить заявку")]],
        resize_keyboard=True,
    )
