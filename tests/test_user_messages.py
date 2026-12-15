from __future__ import annotations

import importlib
from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest
from nonebot import get_driver, init

try:
    get_driver()
except ValueError:
    init()

dream = importlib.import_module("pallas_plugin_dream")


@pytest.mark.asyncio
async def test_wake_when_not_dreaming_replies(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        dream,
        "BotConfig",
        lambda *_args, **_kwargs: SimpleNamespace(is_dreaming=AsyncMock(return_value=False)),
    )
    sent: list[str] = []

    async def fake_finish(message: str) -> None:
        sent.append(message)

    monkeypatch.setattr(dream, "dream_wake", SimpleNamespace(finish=fake_finish))
    event = SimpleNamespace(self_id="1", group_id=2, user_id=3)

    await dream.handle_dream_wake(event)

    assert sent == ["牛牛现在没有在做梦。"]


def test_help_copy_keeps_cleanup_instruction_direct() -> None:
    text = str(dream.__plugin_meta__.extra["menu_data"])
    assert "回复目标消息并 @牛牛 说「不可以」" in text
    assert "与复读" not in text
    knowledge = str(dream.__plugin_meta__.extra["knowledge_sources"])
    assert "群管向" not in knowledge
