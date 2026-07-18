from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.types import CallbackQuery, Message

from bot.config import Config
from bot import keyboards as kb
from bot import texts

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    await message.answer(texts.WELCOME, reply_markup=kb.main_menu())


@router.message(Command("menu"))
async def show_menu(message: Message) -> None:
    await message.answer("Главное меню:", reply_markup=kb.main_menu())


@router.callback_query(F.data == "menu")
async def cb_menu(callback: CallbackQuery) -> None:
    await callback.message.answer("Главное меню:", reply_markup=kb.main_menu())
    await callback.answer()


@router.message(F.text == "🤖 Об услуге")
async def about(message: Message) -> None:
    await message.answer(texts.ABOUT, reply_markup=kb.about_kb())


@router.message(F.text == "⚙️ Как работает")
async def how_it_works(message: Message) -> None:
    await message.answer(texts.HOW_IT_WORKS, reply_markup=kb.about_kb())


@router.callback_query(F.data == "how")
async def how_it_works_cb(callback: CallbackQuery) -> None:
    await callback.message.answer(texts.HOW_IT_WORKS, reply_markup=kb.about_kb())
    await callback.answer()


@router.message(F.text == "🚀 Выгоды")
async def benefits(message: Message) -> None:
    await message.answer(texts.BENEFITS, reply_markup=kb.pricing_kb())


@router.message(F.text == "🧲 Воронка")
async def funnel_start(message: Message) -> None:
    await message.answer(texts.FUNNEL_INTRO)
    await message.answer(
        texts.FUNNEL_STEPS[0],
        reply_markup=kb.funnel_kb(0, len(texts.FUNNEL_STEPS)),
    )


@router.callback_query(F.data.startswith("funnel:"))
async def funnel_step(callback: CallbackQuery) -> None:
    step = int(callback.data.split(":")[1])
    step = max(0, min(step, len(texts.FUNNEL_STEPS) - 1))
    await callback.message.edit_text(
        texts.FUNNEL_STEPS[step],
        reply_markup=kb.funnel_kb(step, len(texts.FUNNEL_STEPS)),
    )
    await callback.answer()


@router.message(F.text == "❓ FAQ")
async def faq(message: Message) -> None:
    await message.answer(texts.FAQ_INTRO, reply_markup=kb.faq_kb())


@router.callback_query(F.data.startswith("faq_"))
async def faq_answer(callback: CallbackQuery) -> None:
    answer = texts.FAQ_ITEMS.get(callback.data)
    if not answer:
        await callback.answer("Вопрос не найден", show_alert=True)
        return
    await callback.message.answer(answer, reply_markup=kb.faq_kb())
    await callback.answer()


@router.message(F.text == "💰 Цены")
async def prices(message: Message) -> None:
    await message.answer(texts.PRICING, reply_markup=kb.pricing_kb())


@router.callback_query(F.data == "prices")
async def prices_cb(callback: CallbackQuery) -> None:
    await callback.message.answer(texts.PRICING, reply_markup=kb.pricing_kb())
    await callback.answer()


@router.message(F.text == "👤 Менеджер")
async def manager(message: Message, config: Config) -> None:
    await message.answer(texts.CONTACT_MANAGER, reply_markup=kb.manager_kb(config))


@router.message(F.text)
async def fallback(message: Message) -> None:
    await message.answer(texts.UNKNOWN, reply_markup=kb.main_menu())
