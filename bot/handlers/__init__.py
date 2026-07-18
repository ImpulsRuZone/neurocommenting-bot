from aiogram import Router

from bot.handlers.common import router as common_router
from bot.handlers.lead import router as lead_router


def setup_routers() -> Router:
    root = Router()
    root.include_router(lead_router)
    root.include_router(common_router)
    return root
