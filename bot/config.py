import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Config:
    bot_token: str
    admin_ids: list[int]
    manager_username: str


def load_config() -> Config:
    token = os.getenv("BOT_TOKEN", "").strip()
    if not token or token.startswith("123456"):
        raise RuntimeError(
            "Укажите реальный BOT_TOKEN в файле .env (скопируйте из .env.example)."
        )

    raw_admins = os.getenv("ADMIN_IDS", "").strip()
    admin_ids = [int(x) for x in raw_admins.split(",") if x.strip().isdigit()]

    manager = os.getenv("MANAGER_USERNAME", "manager").lstrip("@")

    return Config(
        bot_token=token,
        admin_ids=admin_ids,
        manager_username=manager,
    )
