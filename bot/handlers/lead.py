from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from bot.config import Config
from bot import keyboards as kb
from bot import texts
from bot.states import LeadForm

router = Router()


@router.callback_query(F.data == "lead_start")
async def lead_start_cb(callback: CallbackQuery, state: FSMContext) -> None:
    await state.set_state(LeadForm.name)
    await callback.message.answer(texts.LEAD_START, reply_markup=kb.cancel_lead_kb())
    await callback.answer()


@router.message(F.text == "📝 Оставить заявку")
async def lead_start_msg(message: Message, state: FSMContext) -> None:
    await state.set_state(LeadForm.name)
    await message.answer(texts.LEAD_START, reply_markup=kb.cancel_lead_kb())


@router.message(LeadForm.name, F.text == "❌ Отменить заявку")
@router.message(LeadForm.contact, F.text == "❌ Отменить заявку")
async def lead_cancel(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(texts.LEAD_CANCEL, reply_markup=kb.main_menu())


@router.message(LeadForm.name, F.text)
async def lead_name(message: Message, state: FSMContext) -> None:
    name = message.text.strip()
    if len(name) < 2:
        await message.answer("Пожалуйста, укажите имя (минимум 2 символа).")
        return
    await state.update_data(name=name)
    await state.set_state(LeadForm.contact)
    await message.answer(texts.LEAD_CONTACT, reply_markup=kb.cancel_lead_kb())


@router.message(LeadForm.contact, F.text)
async def lead_contact(message: Message, state: FSMContext, config: Config) -> None:
    contact = message.text.strip()
    if len(contact) < 3:
        await message.answer("Укажите телефон, @username или email.")
        return

    data = await state.get_data()
    await state.clear()

    user = message.from_user
    admin_text = (
        "🆕 <b>Новая заявка</b>\n\n"
        f"👤 Имя: {data.get('name')}\n"
        f"📞 Контакт: {contact}\n"
        f"Telegram: @{user.username or '—'}\n"
        f"ID: <code>{user.id}</code>"
    )

    for admin_id in config.admin_ids:
        try:
            await message.bot.send_message(admin_id, admin_text)
        except Exception:
            pass

    await message.answer(texts.LEAD_DONE, reply_markup=kb.main_menu())
